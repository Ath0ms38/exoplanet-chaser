"""Base DuckDB : schéma (section 3.4 de la spécification), exécutions et version du code."""

from __future__ import annotations

import datetime as dt
import subprocess
import uuid
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import duckdb

SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS runs (
    run_id        TEXT PRIMARY KEY,
    stage         TEXT NOT NULL,
    campaign      TEXT,
    code_version  TEXT NOT NULL,
    config_hash   TEXT NOT NULL,
    started_at    TIMESTAMP NOT NULL,
    finished_at   TIMESTAMP,
    outcome       TEXT
);

CREATE TABLE IF NOT EXISTS stars (
    star_id          TEXT PRIMARY KEY,
    gaia_dr4_id      BIGINT UNIQUE NOT NULL,
    ra               DOUBLE,
    dec              DOUBLE,
    pmra             DOUBLE,
    pmdec            DOUBLE,
    parallax         DOUBLE,
    phot_g_mean_mag  DOUBLE
);

CREATE TABLE IF NOT EXISTS candidates (
    cand_id      TEXT PRIMARY KEY,
    star_id      TEXT NOT NULL REFERENCES stars(star_id),
    campaign     TEXT NOT NULL,
    source_ref   TEXT,
    period_in    DOUBLE,
    t0_in        DOUBLE,   -- BJD_TDB
    depth_in     DOUBLE,
    duration_in  DOUBLE,
    status       TEXT NOT NULL,
    created_at   TIMESTAMP NOT NULL,
    updated_at   TIMESTAMP NOT NULL,
    UNIQUE (star_id, campaign)
);

CREATE TABLE IF NOT EXISTS crossmatch (
    star_id     TEXT NOT NULL REFERENCES stars(star_id),
    tic_id      BIGINT,
    method      TEXT NOT NULL,
    sep_arcsec  DOUBLE,
    delta_mag   DOUBLE,
    rank        INTEGER NOT NULL,
    flag        TEXT NOT NULL,
    run_id      TEXT NOT NULL REFERENCES runs(run_id)
);

CREATE TABLE IF NOT EXISTS metrics (
    metric_id     TEXT NOT NULL,
    run_id        TEXT NOT NULL REFERENCES runs(run_id),
    cand_id       TEXT,
    star_id       TEXT,
    module        TEXT NOT NULL,
    test          TEXT NOT NULL,
    name          TEXT NOT NULL,
    value         DOUBLE,
    err_lo        DOUBLE,
    err_hi        DOUBLE,
    unit          TEXT,
    verdict       TEXT NOT NULL,
    figure_path   TEXT,
    inputs_hash   TEXT NOT NULL,
    code_version  TEXT NOT NULL,
    computed_at   TIMESTAMP NOT NULL,
    PRIMARY KEY (metric_id, run_id)
);


CREATE TABLE IF NOT EXISTS scores (
    cand_id        TEXT NOT NULL,
    p_planet       DOUBLE,
    p_interval_lo  DOUBLE,
    p_interval_hi  DOUBLE,
    model_version  TEXT,
    features_hash  TEXT,
    run_id         TEXT NOT NULL REFERENCES runs(run_id)
);

CREATE TABLE IF NOT EXISTS verdicts (
    cand_id             TEXT NOT NULL,
    final_status        TEXT NOT NULL,
    rule_version        TEXT NOT NULL,
    justifying_metrics  TEXT[],
    run_id              TEXT NOT NULL REFERENCES runs(run_id)
);

CREATE TABLE IF NOT EXISTS novelty (
    cand_id            TEXT NOT NULL,
    catalog            TEXT NOT NULL,
    match_id           TEXT,
    separation_arcsec  DOUBLE,
    status             TEXT NOT NULL,
    checked_at         TIMESTAMP NOT NULL
);

CREATE TABLE IF NOT EXISTS labels (
    cand_id  TEXT PRIMARY KEY,
    label    INTEGER NOT NULL,   -- 1 planète (CP/KP), 0 faux positif
    source   TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS agent_texts (
    cand_id     TEXT NOT NULL,
    agent       TEXT NOT NULL,
    text        TEXT NOT NULL,   -- avec des marqueurs {{metric:M-…}}, sans aucun chiffre
    verified    BOOLEAN NOT NULL,
    problems    TEXT,
    model       TEXT,
    run_id      TEXT NOT NULL REFERENCES runs(run_id),
    created_at  TIMESTAMP NOT NULL
);

CREATE TABLE IF NOT EXISTS agent_log (
    call_id     TEXT PRIMARY KEY,
    agent       TEXT NOT NULL,
    tool        TEXT NOT NULL,
    input       TEXT,
    output      TEXT,
    duration_s  DOUBLE,
    tokens      INTEGER,
    called_at   TIMESTAMP NOT NULL
);
"""

VERDICTS = ("pass", "fail", "inconclusive", "not_applicable")


class DirtyTreeError(RuntimeError):
    """Le dépôt Git a des modifications non validées."""


def connect(db_path: Path) -> duckdb.DuckDBPyConnection:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    con = duckdb.connect(str(db_path))
    init_db(con)
    return con


MIGRATIONS = [
    "ALTER TABLE metrics ADD COLUMN IF NOT EXISTS notes TEXT",
    "ALTER TABLE agent_log ADD COLUMN IF NOT EXISTS cand_id TEXT",
    "ALTER TABLE novelty ADD COLUMN IF NOT EXISTS detail TEXT",
]

VIEWS_SQL = """
CREATE OR REPLACE VIEW metrics_latest AS
SELECT m.* FROM metrics m
JOIN runs r USING (run_id)
QUALIFY row_number() OVER (
    PARTITION BY m.metric_id ORDER BY r.started_at DESC, m.computed_at DESC
) = 1;

CREATE OR REPLACE VIEW scores_latest AS
SELECT s.* FROM scores s JOIN runs r USING (run_id)
QUALIFY row_number() OVER (PARTITION BY s.cand_id ORDER BY r.started_at DESC) = 1;

CREATE OR REPLACE VIEW verdicts_latest AS
SELECT v.* FROM verdicts v JOIN runs r USING (run_id)
QUALIFY row_number() OVER (PARTITION BY v.cand_id ORDER BY r.started_at DESC) = 1;

CREATE OR REPLACE VIEW crossmatch_latest AS
SELECT x.* FROM crossmatch x JOIN runs r USING (run_id)
QUALIFY dense_rank() OVER (PARTITION BY x.star_id ORDER BY r.started_at DESC, x.run_id DESC) = 1;

CREATE OR REPLACE VIEW novelty_latest AS
SELECT * FROM novelty
QUALIFY dense_rank() OVER (PARTITION BY cand_id ORDER BY checked_at DESC) = 1;
"""


def init_db(con: duckdb.DuckDBPyConnection) -> None:
    con.execute(SCHEMA_SQL)
    for sql in MIGRATIONS:
        con.execute(sql)
    con.execute(VIEWS_SQL)


def utcnow() -> dt.datetime:
    return dt.datetime.now(dt.UTC).replace(tzinfo=None)


def code_version(repo: Path, allow_dirty: bool = False) -> str:
    """Hash Git de HEAD ; refuse un arbre modifié sauf `allow_dirty` (suffixe `-dirty`)."""
    try:
        head = subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=repo, capture_output=True, text=True, check=True
        ).stdout.strip()
        status = subprocess.run(
            ["git", "status", "--porcelain", "--untracked-files=no"],
            cwd=repo,
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError) as exc:
        if allow_dirty:
            return "uncommitted-dirty"
        raise DirtyTreeError(
            f"Impossible de lire la version Git dans {repo} (dépôt sans commit ?)"
        ) from exc
    if status:
        if not allow_dirty:
            raise DirtyTreeError(
                "Le dépôt a des modifications non validées : validez-les, ou relancez avec "
                "--allow-dirty (le résultat sera marqué -dirty)."
            )
        return f"{head}-dirty"
    return head


@dataclass(frozen=True)
class Run:
    run_id: str
    code_version: str


def start_run(
    con: duckdb.DuckDBPyConnection,
    stage: str,
    campaign: str | None,
    version: str,
    config_hash: str,
) -> Run:
    now = utcnow()
    run_id = f"R-{now:%Y%m%dT%H%M%S}-{uuid.uuid4().hex[:6]}"
    con.execute(
        "INSERT INTO runs VALUES (?, ?, ?, ?, ?, ?, NULL, NULL)",
        [run_id, stage, campaign, version, config_hash, now],
    )
    return Run(run_id, version)


def finish_run(con: duckdb.DuckDBPyConnection, run: Run, outcome: str) -> None:
    con.execute(
        "UPDATE runs SET finished_at = ?, outcome = ? WHERE run_id = ?",
        [utcnow(), outcome, run.run_id],
    )


@dataclass(frozen=True)
class Metric:
    """Une grandeur calculée par le code (règle 1 : jamais par un modèle de langage)."""

    cand_id: str | None
    star_id: str | None
    module: str
    test: str
    name: str
    value: float | None
    verdict: str
    inputs_hash: str
    unit: str | None = None
    err_lo: float | None = None
    err_hi: float | None = None
    figure_path: str | None = None
    notes: str | None = None

    @property
    def metric_id(self) -> str:
        owner = self.cand_id or self.star_id
        return f"M-{owner}-{self.test}-{self.name}"


def write_metrics(con: duckdb.DuckDBPyConnection, run: Run, metrics: Iterable[Metric]) -> int:
    rows: list[Sequence[Any]] = []
    now = utcnow()
    for m in metrics:
        if m.verdict not in VERDICTS:
            raise ValueError(f"Verdict invalide : {m.verdict}")
        if m.cand_id is None and m.star_id is None:
            raise ValueError("Une métrique doit être rattachée à un candidat ou à une étoile")
        rows.append(
            [
                m.metric_id,
                run.run_id,
                m.cand_id,
                m.star_id,
                m.module,
                m.test,
                m.name,
                m.value,
                m.err_lo,
                m.err_hi,
                m.unit,
                m.verdict,
                m.figure_path,
                m.inputs_hash,
                run.code_version,
                now,
                m.notes,
            ]
        )
    if rows:
        con.executemany(
            "INSERT INTO metrics (metric_id, run_id, cand_id, star_id, module, test, name, value, "
            "err_lo, err_hi, unit, verdict, figure_path, inputs_hash, code_version, computed_at, "
            "notes) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            rows,
        )
    return len(rows)
