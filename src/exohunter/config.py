"""Reading the YAML configuration files.

A `null` value means "TO VERIFY": reading it with `require*` raises
`UnverifiedValueError` instead of guessing (rule 2 of the specification).
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

import yaml


class ConfigError(Exception):
    """Invalid or incomplete configuration."""


class UnverifiedValueError(ConfigError):
    """Required value still marked "TO VERIFY" (null) in the configuration."""


_MISSING = object()


class Config:
    """Read-only view of a YAML dictionary, with dotted-path access."""

    def __init__(self, data: dict[str, Any], source: str) -> None:
        self._data = data
        self.source = source

    @classmethod
    def load(cls, path: Path) -> Config:
        with path.open(encoding="utf-8") as fh:
            data = yaml.safe_load(fh) or {}
        if not isinstance(data, dict):
            raise ConfigError(f"{path}: the root must be a dictionary")
        return cls(data, str(path))

    def _lookup(self, dotted: str) -> Any:
        node: Any = self._data
        for part in dotted.split("."):
            if not isinstance(node, dict) or part not in node:
                return _MISSING
            node = node[part]
        return node

    def get(self, dotted: str, default: Any = None) -> Any:
        value = self._lookup(dotted)
        return default if value is _MISSING else value

    def require(self, dotted: str) -> Any:
        value = self._lookup(dotted)
        if value is _MISSING:
            raise ConfigError(f'{self.source}: missing key "{dotted}"')
        if value is None:
            raise UnverifiedValueError(
                f'{self.source}: "{dotted}" is null (TO VERIFY). Confirm the value '
                "against the real schema (exohunter schema, docs/gaia_dr4_schema.md) before continuing."
            )
        return value

    def require_str(self, dotted: str) -> str:
        value = self.require(dotted)
        if not isinstance(value, str):
            raise ConfigError(f'{self.source}: "{dotted}" must be a string')
        return value

    def require_float(self, dotted: str) -> float:
        value = self.require(dotted)
        if isinstance(value, bool) or not isinstance(value, int | float):
            raise ConfigError(f'{self.source}: "{dotted}" must be a number')
        return float(value)

    def require_int(self, dotted: str) -> int:
        value = self.require(dotted)
        if isinstance(value, bool) or not isinstance(value, int):
            raise ConfigError(f'{self.source}: "{dotted}" must be an integer')
        return value

    def as_dict(self) -> dict[str, Any]:
        return json.loads(json.dumps(self._data))  # type: ignore[no-any-return]

    def digest(self) -> str:
        canonical = json.dumps(self._data, sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(canonical.encode()).hexdigest()


def project_root() -> Path:
    """Repository root: first parent containing pyproject.toml, otherwise the current folder."""
    here = Path.cwd().resolve()
    for candidate in (here, *here.parents):
        if (candidate / "pyproject.toml").exists() and (candidate / "configs").is_dir():
            return candidate
    return here


def load_settings(root: Path | None = None) -> Config:
    root = root or project_root()
    return Config.load(root / "configs" / "default.yaml")


def load_thresholds(root: Path | None = None) -> Config:
    root = root or project_root()
    return Config.load(root / "configs" / "thresholds.yaml")


def load_campaign(name: str, root: Path | None = None) -> Config:
    root = root or project_root()
    path = root / "configs" / "campaigns" / f"{name}.yaml"
    if not path.exists():
        raise ConfigError(f"Unknown campaign: {name} ({path} not found)")
    cfg = Config.load(path)
    if cfg.require_str("name") != name:
        raise ConfigError(f"{path}: the name field does not match the file name")
    return cfg


def combined_digest(*configs: Config) -> str:
    h = hashlib.sha256()
    for cfg in configs:
        h.update(cfg.digest().encode())
    return h.hexdigest()
