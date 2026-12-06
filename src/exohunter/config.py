"""Lecture des fichiers YAML de configuration.

Une valeur `null` signifie « À VÉRIFIER » : la lire avec `require*` lève
`UnverifiedValueError` au lieu de deviner (règle 2 de la spécification).
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

import yaml


class ConfigError(Exception):
    """Configuration invalide ou incomplète."""


class UnverifiedValueError(ConfigError):
    """Valeur requise encore marquée « À VÉRIFIER » (null) dans la configuration."""


_MISSING = object()


class Config:
    """Vue en lecture seule sur un dictionnaire YAML, avec accès par chemin pointé."""

    def __init__(self, data: dict[str, Any], source: str) -> None:
        self._data = data
        self.source = source

    @classmethod
    def load(cls, path: Path) -> Config:
        with path.open(encoding="utf-8") as fh:
            data = yaml.safe_load(fh) or {}
        if not isinstance(data, dict):
            raise ConfigError(f"{path} : la racine doit être un dictionnaire")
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
            raise ConfigError(f"{self.source} : clé absente « {dotted} »")
        if value is None:
            raise UnverifiedValueError(
                f"{self.source} : « {dotted} » vaut null (À VÉRIFIER). Confirmez la valeur "
                "sur le schéma réel (exohunter schema, docs/gaia_dr4_schema.md) avant de continuer."
            )
        return value

    def require_str(self, dotted: str) -> str:
        value = self.require(dotted)
        if not isinstance(value, str):
            raise ConfigError(f"{self.source} : « {dotted} » doit être une chaîne")
        return value

    def require_float(self, dotted: str) -> float:
        value = self.require(dotted)
        if isinstance(value, bool) or not isinstance(value, int | float):
            raise ConfigError(f"{self.source} : « {dotted} » doit être un nombre")
        return float(value)

    def require_int(self, dotted: str) -> int:
        value = self.require(dotted)
        if isinstance(value, bool) or not isinstance(value, int):
            raise ConfigError(f"{self.source} : « {dotted} » doit être un entier")
        return value

    def as_dict(self) -> dict[str, Any]:
        return json.loads(json.dumps(self._data))  # type: ignore[no-any-return]

    def digest(self) -> str:
        canonical = json.dumps(self._data, sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(canonical.encode()).hexdigest()


def project_root() -> Path:
    """Racine du dépôt : premier parent contenant pyproject.toml, sinon le dossier courant."""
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
        raise ConfigError(f"Campagne inconnue : {name} ({path} absent)")
    cfg = Config.load(path)
    if cfg.require_str("name") != name:
        raise ConfigError(f"{path} : le champ name ne correspond pas au nom du fichier")
    return cfg


def combined_digest(*configs: Config) -> str:
    h = hashlib.sha256()
    for cfg in configs:
        h.update(cfg.digest().encode())
    return h.hexdigest()
