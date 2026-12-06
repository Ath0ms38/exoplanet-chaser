from __future__ import annotations

from pathlib import Path

import pytest

from exohunter.ingest.cache import OFFLINE_ENV, Cache, CacheCorrupted, CacheMiss, safe_key


def test_fetch_once_then_reuse(tmp_path: Path) -> None:
    cache = Cache(tmp_path)
    calls = []

    def fetch() -> bytes:
        calls.append(1)
        return b"payload"

    a = cache.get_or_fetch("gaia", "prod", "k1", "vot", fetch, {"url": "u"})
    b = cache.get_or_fetch("gaia", "prod", "k1", "vot", fetch, {"url": "u"})
    assert calls == [1]
    assert a.sha256 == b.sha256
    assert a.read_bytes() == b"payload"
    assert a.meta["origin"] == {"url": "u"}
    assert not list(tmp_path.rglob("*.part"))


def test_offline_miss_raises(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv(OFFLINE_ENV, "1")
    with pytest.raises(CacheMiss):
        Cache(tmp_path).get_or_fetch("gaia", "p", "k", "vot", lambda: b"x", {})


def test_offline_hit_works(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    cache = Cache(tmp_path)
    cache.get_or_fetch("gaia", "p", "k", "vot", lambda: b"x", {})
    monkeypatch.setenv(OFFLINE_ENV, "1")
    assert cache.get_or_fetch("gaia", "p", "k", "vot", lambda: b"y", {}).read_bytes() == b"x"


def test_tampered_file_detected(tmp_path: Path) -> None:
    cache = Cache(tmp_path)
    f = cache.get_or_fetch("gaia", "p", "k", "vot", lambda: b"x", {})
    f.path.write_bytes(b"changed")
    with pytest.raises(CacheCorrupted):
        cache.lookup("gaia", "p", "k", "vot")


def test_never_overwrites(tmp_path: Path) -> None:
    cache = Cache(tmp_path)
    path = cache.path_for("gaia", "p", "k", "vot")
    path.parent.mkdir(parents=True)
    path.write_bytes(b"orphan")  # fichier sans .meta.json
    with pytest.raises(CacheCorrupted):
        cache.get_or_fetch("gaia", "p", "k", "vot", lambda: b"new", {})
    assert path.read_bytes() == b"orphan"


def test_safe_key_is_deterministic_and_distinct() -> None:
    assert safe_key("abc") == "abc"
    assert safe_key("a b") == safe_key("a b")
    assert safe_key("a b") != safe_key("a/b")
