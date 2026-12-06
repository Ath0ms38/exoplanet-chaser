"""Contexte partagé des commandes : configuration, cache, base, version du code."""

from __future__ import annotations

import functools
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
from typing import Any, TypeVar

import duckdb
import httpx
import typer

from exohunter.config import (
    Config,
    ConfigError,
    combined_digest,
    load_settings,
    load_thresholds,
    project_root,
)
from exohunter.ingest import gaia
from exohunter.ingest.cache import Cache, CacheCorrupted, CacheMiss, offline
from exohunter.ingest.gaia import MissingColumnError, Schema
from exohunter.ingest.tap import TapClient, TapError
from exohunter.store import DirtyTreeError, Run, code_version, connect, finish_run, start_run

F = TypeVar("F", bound=Callable[..., Any])
EXPECTED_ERRORS: tuple[type[BaseException], ...] = (
    ConfigError,
    MissingColumnError,
    CacheMiss,
    CacheCorrupted,
    DirtyTreeError,
    TapError,
)
# Erreurs de données propres à un candidat : on les note et on passe au suivant.
DATA_ERRORS: tuple[type[BaseException], ...] = (
    CacheMiss,
    MissingColumnError,
    ValueError,
    KeyError,
    RuntimeError,
    httpx.HTTPError,
)


@dataclass
class Ctx:
    root: Path
    settings: Config
    thresholds: Config
    cache: Cache
    db_path: Path
    version: str

    @classmethod
    def build(cls, allow_dirty: bool, need_version: bool = True) -> Ctx:
        """Vérifie la version Git dès le départ, avant tout téléchargement (règle 5).

        `need_version=False` pour les commandes qui n'écrivent aucun résultat (schéma, rapports).
        """
        root = project_root()
        settings = load_settings(root)
        return cls(
            root=root,
            settings=settings,
            thresholds=load_thresholds(root),
            cache=Cache(root / settings.require_str("paths.data") / "raw"),
            db_path=root / settings.require_str("paths.db"),
            version=code_version(root, allow_dirty) if need_version else "n/a",
        )

    def tap(self) -> TapClient | None:
        if offline():
            return None
        return TapClient(
            self.settings.require_str("gaia.tap_url"),
            min_interval_s=self.settings.require_float("gaia.min_interval_s"),
            max_retries=self.settings.require_int("gaia.max_retries"),
        )

    def path(self, key: str) -> Path:
        return self.root / self.settings.require_str(key)

    def schema(self, tap: TapClient | None) -> Schema:
        schema, _ = gaia.fetch_schema(
            tap, self.cache, self.settings.require_str("gaia.schema_prefix")
        )
        return schema

    @contextmanager
    def run(
        self, stage: str, campaign: Config | None
    ) -> Iterator[tuple[duckdb.DuckDBPyConnection, Run]]:
        digest = combined_digest(self.settings, self.thresholds, *([campaign] if campaign else []))
        con = connect(self.db_path)
        name = campaign.require_str("name") if campaign else None
        run = start_run(con, stage, name, self.version, digest)
        try:
            yield con, run
        except BaseException:
            finish_run(con, run, "error")
            raise
        else:
            finish_run(con, run, "ok")
        finally:
            con.close()


def handled(fn: F) -> F:
    @functools.wraps(fn)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        try:
            return fn(*args, **kwargs)
        except EXPECTED_ERRORS as exc:
            typer.secho(f"Erreur : {exc}", fg=typer.colors.RED, err=True)
            raise typer.Exit(2) from exc

    return wrapper  # type: ignore[return-value]
