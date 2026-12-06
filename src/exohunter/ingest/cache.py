"""Cache des données brutes, écrit une seule fois (règle 3).

Chaque fichier `data/raw/<source>/<product>/<clé>.<ext>` est accompagné d'un
`.meta.json` (empreinte SHA-256, horodatage, origine). Un fichier existant n'est
jamais réécrit ; son empreinte est revérifiée à chaque lecture.
Avec `EXOHUNTER_OFFLINE=1`, une absence dans le cache est une erreur.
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
    """Le service a répondu sans contenu (traité comme une donnée indisponible)."""


class CacheMiss(RuntimeError):
    """Donnée absente du cache alors que le mode hors ligne est actif."""


class CacheCorrupted(RuntimeError):
    """L'empreinte d'un fichier du cache ne correspond plus à son .meta.json."""


def offline() -> bool:
    return os.environ.get(OFFLINE_ENV, "") not in ("", "0", "false", "False")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def safe_key(key: str) -> str:
    """Clé de fichier lisible et déterministe ; ajoute une empreinte si la clé a été modifiée."""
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
            with self._locked(path):  # écriture en cours ailleurs : attendre sa fin
                if not meta_path.exists():
                    raise CacheCorrupted(f"{path} existe sans {meta_path.name}")
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        digest = sha256_bytes(path.read_bytes())
        if digest != meta.get("sha256"):
            raise CacheCorrupted(f"Empreinte modifiée pour {path} : fichier brut altéré")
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
        """Rend la version en cache ; sinon appelle `fetch`, écrit le fichier et ses métadonnées.

        Un verrou par entrée (fichier `.lock`, valable entre fils et entre processus) : une seule
        requête par entrée, les autres attendent puis relisent (cas réel : deux TOI d'une même
        étoile demandés en même temps).
        """
        cached = self.lookup(source, product, key, ext)
        if cached is not None:
            return cached
        if offline():
            raise CacheMiss(f"Hors ligne et absent du cache : {source}/{product}/{key}")
        path = self.path_for(source, product, key, ext)
        path.parent.mkdir(parents=True, exist_ok=True)
        with self._locked(path):
            cached = self.lookup(source, product, key, ext)
            if cached is not None:
                return cached
            data = fetch()
            if not data.strip():
                # Une réponse vide n'est jamais mise en cache : le cache n'est jamais réécrit,
                # elle bloquerait la source pour toujours (cas réel DataLink, 6 décembre 2026).
                raise EmptyResponse(f"Réponse vide, non mise en cache : {source}/{product}/{key}")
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
            # Écriture atomique et sans écrasement : os.link échoue si la cible existe déjà.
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
