"""Rapport de croisement Gaia DR4 ↔ TIC (porte de la phase 0)."""

from __future__ import annotations

import datetime as dt
from pathlib import Path
from typing import Any

import duckdb
from jinja2 import Environment, PackageLoader, select_autoescape

QUERY = """
WITH latest AS (
    SELECT x.*, row_number() OVER (PARTITION BY x.star_id ORDER BY r.started_at DESC) AS k,
           r.started_at
    FROM crossmatch x JOIN runs r USING (run_id)
),
last_run AS (
    SELECT star_id, run_id FROM latest WHERE k = 1
)
SELECT c.cand_id, s.star_id, s.gaia_dr4_id, s.ra, s.dec, s.phot_g_mean_mag,
       x.tic_id, x.method, x.sep_arcsec, x.delta_mag, x.rank, x.flag, x.run_id
FROM candidates c
JOIN stars s USING (star_id)
LEFT JOIN last_run lr USING (star_id)
LEFT JOIN crossmatch x ON x.star_id = s.star_id AND x.run_id = lr.run_id
WHERE c.campaign = ?
ORDER BY c.cand_id, x.rank
"""


def collect(con: duckdb.DuckDBPyConnection, campaign: str) -> dict[str, Any]:
    cur = con.execute(QUERY, [campaign])
    names = [d[0] for d in cur.description]
    rows = [dict(zip(names, r, strict=True)) for r in cur.fetchall()]
    per_cand: dict[str, dict[str, Any]] = {}
    for r in rows:
        entry = per_cand.setdefault(
            r["cand_id"],
            {
                "cand_id": r["cand_id"],
                "star_id": r["star_id"],
                "gaia_dr4_id": r["gaia_dr4_id"],
                "ra": r["ra"],
                "dec": r["dec"],
                "gmag": r["phot_g_mean_mag"],
                "matches": [],
                "flag": None,
                "run_id": r["run_id"],
            },
        )
        if r["flag"] is not None:
            entry["matches"].append(r)
    for entry in per_cand.values():
        flags = {m["flag"] for m in entry["matches"]}
        if not flags:
            entry["flag"] = "not_run"
        elif "ambiguous" in flags:
            entry["flag"] = "ambiguous"
        elif "unique" in flags:
            entry["flag"] = "unique"
        else:
            entry["flag"] = "missing"
    counts: dict[str, int] = {"unique": 0, "ambiguous": 0, "missing": 0, "not_run": 0}
    for entry in per_cand.values():
        counts[entry["flag"]] += 1
    return {"candidates": list(per_cand.values()), "counts": counts, "total": len(per_cand)}


def render(
    con: duckdb.DuckDBPyConnection, campaign: str, expected: int | None, out: Path
) -> dict[str, Any]:
    data = collect(con, campaign)
    env = Environment(
        loader=PackageLoader("exohunter.report", "templates"),
        autoescape=select_autoescape(["html"]),
    )
    html = env.get_template("crossmatch.html.j2").render(
        campaign=campaign,
        expected=expected,
        generated_at=dt.datetime.now(dt.UTC).strftime("%Y-%m-%d %H:%M UTC"),
        **data,
    )
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    return data
