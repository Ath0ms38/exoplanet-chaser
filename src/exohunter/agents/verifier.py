"""Vérificateur de chiffres (règle 1) : un texte d'agent ne contient aucun nombre écrit par
le modèle ; chaque valeur est un marqueur {{metric:M-…}} ou {{score:EH-…}} remplacé par la
valeur stockée en base."""

from __future__ import annotations

import re
from collections.abc import Iterable
from dataclasses import dataclass

import duckdb

METRIC = re.compile(r"\{\{metric:(M-[A-Za-z0-9_.\-]+)\}\}")
SCORE = re.compile(r"\{\{score:(EH-\d+)\}\}")
# Identifiants autorisés malgré leurs chiffres (noms d'objets, pas des mesures).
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
    problems = [f"métrique inconnue : {m}" for m in METRIC.findall(text) if m not in known]
    problems += [f"score inconnu : {c}" for c in SCORE.findall(text) if cands and c not in cands]
    stripped = SCORE.sub(" ", METRIC.sub(" ", text))
    for pat in ALLOWED:
        stripped = pat.sub(" ", stripped)
    for m in re.finditer(r"\d[\d\s.,]*", stripped):
        ctx = stripped[max(0, m.start() - 20) : m.end() + 20].replace("\n", " ")
        problems.append(f"chiffre écrit hors marqueur : « …{ctx.strip()}… »")
    return Check(not problems, problems)


def _fmt(value: float | None, lo: float | None, hi: float | None, unit: str | None) -> str:
    if value is None:
        return "non disponible"
    v = f"{value:.4g}"
    if lo is not None and hi is not None:
        v = (
            f"{v} (−{lo:.2g} / +{hi:.2g})"
            if abs(lo - hi) > 1e-12 * max(abs(lo), 1)
            else f"{v} ± {lo:.2g}"
        )
    return f"{v} {unit}" if unit and unit != "frac" else v


def render(text: str, con: duckdb.DuckDBPyConnection) -> str:
    """Remplace chaque marqueur par la valeur de la base (formatage fait par le code)."""

    def metric(m: re.Match[str]) -> str:
        row = con.execute(
            "SELECT value, err_lo, err_hi, unit, verdict FROM metrics_latest WHERE metric_id = ?",
            [m.group(1)],
        ).fetchone()
        if row is None:
            return "[valeur introuvable]"
        value, lo, hi, unit, verdict = row
        return _fmt(value, lo, hi, unit) if m.group(1).split("-")[-1] != "verdict" else str(verdict)

    def score(m: re.Match[str]) -> str:
        row = con.execute(
            "SELECT p_planet, p_interval_lo, p_interval_hi FROM scores_latest WHERE cand_id = ?",
            [m.group(1)],
        ).fetchone()
        if row is None or row[0] is None:
            return "[score non calculé]"
        return f"{row[0]:.2f} (intervalle {row[1]:.2f}–{row[2]:.2f})"

    return SCORE.sub(score, METRIC.sub(metric, text))
