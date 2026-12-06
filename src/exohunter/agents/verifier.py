"""Number checker (rule 1): an agent text contains no number written by
the model; every value is a {{metric:M-…}} or {{score:EH-…}} marker replaced by the
value stored in the database."""

from __future__ import annotations

import re
from collections.abc import Iterable
from dataclasses import dataclass

import duckdb

METRIC = re.compile(r"\{\{metric:(M-[A-Za-z0-9_.\-]+)\}\}")
SCORE = re.compile(r"\{\{score:(EH-\d+)\}\}")
# Identifiers allowed despite their digits (object names, not measurements).
ALLOWED = [
    re.compile(r"\bEH-\d+\b"),
    re.compile(r"\bST-\d+\b"),
    re.compile(r"\bTIC[ -]?\d+\b"),
    re.compile(r"\bTOI[ -]?\d+(\.\d+)?\b"),
    re.compile(r"\bGaia DR[234]( \d+)?\b"),
    re.compile(r"\bDR[234]\b"),
    re.compile(r"\bGaia-(TROI|ASOI|RVOI)-\d+\b"),
]


@dataclass(frozen=True)
class Check:
    ok: bool
    problems: list[str]


def check(text: str, known_metric_ids: Iterable[str], known_cands: Iterable[str] = ()) -> Check:
    known = set(known_metric_ids)
    cands = set(known_cands)
    problems = [f"unknown metric: {m}" for m in METRIC.findall(text) if m not in known]
    problems += [f"unknown score: {c}" for c in SCORE.findall(text) if cands and c not in cands]
    stripped = SCORE.sub(" ", METRIC.sub(" ", text))
    for pat in ALLOWED:
        stripped = pat.sub(" ", stripped)
    for m in re.finditer(r"\d[\d\s.,]*", stripped):
        ctx = stripped[max(0, m.start() - 20) : m.end() + 20].replace("\n", " ")
        problems.append(f'number written outside a marker: "…{ctx.strip()}…"')
    return Check(not problems, problems)


def _fmt(value: float | None, lo: float | None, hi: float | None, unit: str | None) -> str:
    if value is None:
        return "not available"
    v = f"{value:.4g}"
    if lo is not None and hi is not None:
        v = (
            f"{v} (−{lo:.2g} / +{hi:.2g})"
            if abs(lo - hi) > 1e-12 * max(abs(lo), 1)
            else f"{v} ± {lo:.2g}"
        )
    return f"{v} {unit}" if unit and unit != "frac" else v


def render(text: str, con: duckdb.DuckDBPyConnection) -> str:
    """Replace each marker with the value from the database (formatting done by the code)."""

    def metric(m: re.Match[str]) -> str:
        row = con.execute(
            "SELECT value, err_lo, err_hi, unit, verdict FROM metrics_latest WHERE metric_id = ?",
            [m.group(1)],
        ).fetchone()
        if row is None:
            return "[value not found]"
        value, lo, hi, unit, verdict = row
        return _fmt(value, lo, hi, unit) if m.group(1).split("-")[-1] != "verdict" else str(verdict)

    def score(m: re.Match[str]) -> str:
        row = con.execute(
            "SELECT p_planet, p_interval_lo, p_interval_hi FROM scores_latest WHERE cand_id = ?",
            [m.group(1)],
        ).fetchone()
        if row is None or row[0] is None:
            return "[score not computed]"
        return f"{row[0]:.2f} (interval {row[1]:.2f}–{row[2]:.2f})"

    return SCORE.sub(score, METRIC.sub(metric, text))
