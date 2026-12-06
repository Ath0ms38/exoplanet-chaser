"""Cache of raw data, written only once (rule 3).

Each file `data/raw/<source>/<product>/<key>.<ext>` comes with a
`.meta.json` (SHA-256 fingerprint, timestamp, origin). An existing file is
never rewritten; its fingerprint is re-checked on every read.
With `EXOHUNTER_OFFLINE=1`, a missing cache entry is an error.
"""

from __future__ import annotations

import datetime as dt
import fcntl
import hashlib
import json
import os
import re
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
from typing import Any

OFFLINE_ENV = "EXOHUNTER_OFFLINE"
_SAFE = re.compile(r"[^A-Za-z0-9._-]+")


class EmptyResponse(ValueError):
    """The service answered with no content (treated as unavailable data)."""


class CacheMiss(RuntimeError):
    """Data missing from the cache while offline mode is on."""


class CacheCorrupted(RuntimeError):
    """A cache file's fingerprint no longer matches its .meta.json."""


def offline() -> bool:
    return os.environ.get(OFFLINE_ENV, "") not in ("", "0", "false", "False")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def safe_key(key: str) -> str:
    """Readable, deterministic file key; adds a fingerprint if the key was modified."""
    cleaned = _SAFE.sub("_", key).strip("_")[:80]
    if cleaned != key:
        cleaned = f"{cleaned}-{sha256_bytes(key.encode())[:12]}"
    return cleaned


@dataclass(frozen=True)
class CachedFile:
    path: Path
    sha256: str
    meta: dict[str, Any]

    def read_bytes(self) -> bytes:
        return self.path.read_bytes()


class Cache:
    def __init__(self, root: Path) -> None:
        self.root = root

    def path_for(self, source: str, product: str, key: str, ext: str) -> Path:
        return self.root / safe_key(source) / safe_key(product) / f"{safe_key(key)}.{ext}"

    @staticmethod
    def _meta_path(path: Path) -> Path:
        return path.with_name(path.name + ".meta.json")

    def lookup(self, source: str, product: str, key: str, ext: str) -> CachedFile | None:
        path = self.path_for(source, product, key, ext)
        meta_path = self._meta_path(path)
        if not path.exists():
            return None
        if not meta_path.exists():
            with self._locked(path):  # a write is in progress elsewhere: wait for it to finish
                if not meta_path.exists():
                    raise CacheCorrupted(f"{path} exists without {meta_path.name}")
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        digest = sha256_bytes(path.read_bytes())
        if digest != meta.get("sha256"):
            raise CacheCorrupted(f"Fingerprint changed for {path}: raw file altered")
        return CachedFile(path, digest, meta)

    def get_or_fetch(
        self,
        source: str,
        product: str,
        key: str,
        ext: str,
        fetch: Callable[[], bytes],
        origin: dict[str, Any],
    ) -> CachedFile:
        """Return the cached version; otherwise call `fetch`, write the file and its metadata.

        One lock per entry (`.lock` file, valid across threads and processes): a single
        request per entry, the others wait and then re-read (real case: two TOIs of the same
        star requested at the same time).
        """
        cached = self.lookup(source, product, key, ext)
        if cached is not None:
            return cached
        if offline():
            raise CacheMiss(f"Offline and not in the cache: {source}/{product}/{key}")
        path = self.path_for(source, product, key, ext)
        path.parent.mkdir(parents=True, exist_ok=True)
        with self._locked(path):
            cached = self.lookup(source, product, key, ext)
            if cached is not None:
                return cached
            data = fetch()
            if not data.strip():
                # An empty response is never cached: the cache is never rewritten, so
                # it would block the source for good (real DataLink case, 6 December 2026).
                raise EmptyResponse(f"Empty response, not cached: {source}/{product}/{key}")
            digest = sha256_bytes(data)
            meta = {
                "source": source,
                "product": product,
                "key": key,
                "sha256": digest,
                "size": len(data),
                "fetched_at": dt.datetime.now(dt.UTC).isoformat(),
                "origin": origin,
            }
            # Atomic write with no overwrite: os.link fails if the target already exists.
            tmp = path.with_name(f"{path.name}.{os.getpid()}.part")
            tmp.write_bytes(data)
            try:
                os.link(tmp, path)
            finally:
                tmp.unlink(missing_ok=True)
            self._meta_path(path).write_text(
                json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8"
            )
        return CachedFile(path, digest, meta)

    @contextmanager
    def _locked(self, path: Path) -> Iterator[None]:
        lock = path.with_name(path.name + ".lock")
        lock.parent.mkdir(parents=True, exist_ok=True)
        with lock.open("a") as fh:
            fcntl.flock(fh, fcntl.LOCK_EX)
            try:
                yield
            finally:
                fcntl.flock(fh, fcntl.LOCK_UN)
