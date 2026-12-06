from __future__ import annotations

from pathlib import Path

import pytest

from exohunter.config import Config, ConfigError, UnverifiedValueError, load_campaign

ROOT = Path(__file__).resolve().parents[1]


def test_null_value_is_unverified() -> None:
    cfg = Config({"a": {"b": None, "c": 2}}, "t")
    with pytest.raises(UnverifiedValueError, match="À VÉRIFIER"):
        cfg.require("a.b")
    assert cfg.require_int("a.c") == 2
    assert cfg.get("a.b", "x") is None


def test_missing_key_is_config_error() -> None:
    cfg = Config({}, "t")
    with pytest.raises(ConfigError):
        cfg.require("a.b")


def test_type_checks() -> None:
    cfg = Config({"s": "x", "f": 1.5, "b": True}, "t")
    with pytest.raises(ConfigError):
        cfg.require_float("s")
    with pytest.raises(ConfigError):
        cfg.require_int("b")
    assert cfg.require_float("f") == 1.5


def test_digest_is_order_independent() -> None:
    assert Config({"a": 1, "b": 2}, "x").digest() == Config({"b": 2, "a": 1}, "y").digest()


def test_shipped_configs_load() -> None:
    camp = load_campaign("gaia_dr4_new_362", ROOT)
    assert camp.require_int("expected_count") == 362
    # Le filtre des 362 n'est pas encore confirmé : il doit rester null jusqu'à vérification.
    with pytest.raises(UnverifiedValueError):
        camp.require("query.where")
