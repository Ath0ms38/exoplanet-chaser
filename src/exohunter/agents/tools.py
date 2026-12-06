"""Outils en lecture seule sur la base, partagés par le serveur MCP et les agents."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

import duckdb


def _rows(con: duckdb.DuckDBPyConnection, sql: str, params: list[Any]) -> list[dict[str, Any]]:
    cur = con.execute(sql, params)
    cols = [d[0] for d in cur.description]
    return [
        dict(
            zip(
                cols,
                (
                    str(v) if not isinstance(v, (int, float, str, bool, type(None))) else v
                    for v in r
                ),
                strict=True,
            )
        )
        for r in cur.fetchall()
    ]


def get_candidate(con: duckdb.DuckDBPyConnection, cand_id: str) -> dict[str, Any]:
    cand = _rows(
        con,
        "SELECT c.cand_id, c.campaign, c.status, s.star_id, s.gaia_dr4_id FROM candidates c "
        "JOIN stars s USING (star_id) WHERE c.cand_id = ?",
        [cand_id],
    )
    if not cand:
        return {"error": f"candidat inconnu : {cand_id}"}
    out = cand[0]
    out["crossmatch"] = _rows(
        con,
        "SELECT tic_id, method, rank, flag FROM crossmatch_latest WHERE star_id = ? ORDER BY rank",
        [out["star_id"]],
    )
    out["verdict"] = _rows(
        con,
        "SELECT final_status, rule_version, justifying_metrics FROM verdicts_latest WHERE cand_id = ?",
        [cand_id],
    )
    row = con.execute("SELECT count(*) FROM scores_latest WHERE cand_id = ?", [cand_id]).fetchone()
    out["score_available"] = bool(row and row[0])
    return out


def list_metrics(
    con: duckdb.DuckDBPyConnection, cand_id: str, module: str | None = None
) -> list[dict[str, Any]]:
    """Métriques les plus récentes. Les valeurs servent au raisonnement ; dans le texte, on cite
    l'identifiant `metric_id` sous la forme {{metric:<metric_id>}}, jamais la valeur."""
    sql = "SELECT metric_id, module, test, name, value, err_lo, err_hi, unit, verdict, notes FROM metrics_latest WHERE cand_id = ?"
    params: list[Any] = [cand_id]
    if module:
        sql += " AND module = ?"
        params.append(module)
    return _rows(con, sql + " ORDER BY module, test, name", params)


def list_novelty(con: duckdb.DuckDBPyConnection, cand_id: str) -> list[dict[str, Any]]:
    return _rows(
        con,
        "SELECT catalog, match_id, status, detail FROM novelty_latest WHERE cand_id = ? ORDER BY catalog",
        [cand_id],
    )


def get_score(con: duckdb.DuckDBPyConnection, cand_id: str) -> dict[str, Any]:
    rows = _rows(con, "SELECT model_version FROM scores_latest WHERE cand_id = ?", [cand_id])
    if not rows:
        return {"score": None}
    return {"model_version": rows[0]["model_version"], "cite_as": f"{{{{score:{cand_id}}}}}"}


TOOL_SPECS: list[dict[str, Any]] = [
    {
        "name": "get_candidate",
        "description": "Identité du candidat : campagne, étoile, identifiant Gaia DR4, croisement TIC, verdict final.",
        "input_schema": {
            "type": "object",
            "properties": {"cand_id": {"type": "string"}},
            "required": ["cand_id"],
            "additionalProperties": False,
        },
    },
    {
        "name": "list_metrics",
        "description": (
            "Métriques calculées par le pipeline (tests et ajustements). Chaque ligne a un metric_id ; "
            "pour mentionner une valeur dans le texte, écrire {{metric:<metric_id>}}. Filtre facultatif par module "
            "(detect, vet_tess, vet_gaia, characterize)."
        ),
        "input_schema": {
            "type": "object",
            "properties": {"cand_id": {"type": "string"}, "module": {"type": "string"}},
            "required": ["cand_id"],
            "additionalProperties": False,
        },
    },
    {
        "name": "list_novelty",
        "description": "Résultats des recherches dans les catalogues (TOI, CTOI, exoplanet.eu, Gaia, SIMBAD, VSX, binaires TESS).",
        "input_schema": {
            "type": "object",
            "properties": {"cand_id": {"type": "string"}},
            "required": ["cand_id"],
            "additionalProperties": False,
        },
    },
    {
        "name": "get_score",
        "description": "Disponibilité de la probabilité calibrée ; pour la citer, écrire le marqueur renvoyé (cite_as).",
        "input_schema": {
            "type": "object",
            "properties": {"cand_id": {"type": "string"}},
            "required": ["cand_id"],
            "additionalProperties": False,
        },
    },
]

HANDLERS: dict[str, Callable[..., Any]] = {
    "get_candidate": get_candidate,
    "list_metrics": list_metrics,
    "list_novelty": list_novelty,
    "get_score": get_score,
}


def call(con: duckdb.DuckDBPyConnection, name: str, args: dict[str, Any]) -> str:
    if name not in HANDLERS:
        raise KeyError(f"outil inconnu : {name}")
    return json.dumps(HANDLERS[name](con, **args), ensure_ascii=False, default=str)
