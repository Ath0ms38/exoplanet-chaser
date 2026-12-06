"""Écriture du registre en base : étoiles, candidats et correspondances TIC."""

from __future__ import annotations

import math
from collections.abc import Callable, Sequence

import duckdb
import numpy as np
from astropy.table import Table

from exohunter.config import Config
from exohunter.ingest.gaia import CampaignColumns, Schema
from exohunter.registry.crossmatch import Match, TicRow, overall_flag
from exohunter.registry.models import Star
from exohunter.store import Run, utcnow
from exohunter.timescales import gaia_to_bjd_tdb

DAY_UNITS = ("d", "day", "days")


def _f(value: object) -> float | None:
    if value is None or np.ma.is_masked(value):
        return None
    try:
        out = float(value)  # type: ignore[arg-type]
    except (TypeError, ValueError):
        return None
    return None if math.isnan(out) else out


def _i(value: object) -> int | None:
    if value is None or np.ma.is_masked(value):
        return None
    text = str(value).strip()
    if not text or text.lower() in ("nan", "none", "--"):
        return None
    try:
        return int(float(text)) if "." in text or "e" in text.lower() else int(text)
    except ValueError:
        return None


def _next_id(con: duckdb.DuckDBPyConnection, table: str, column: str, prefix: str) -> int:
    row = con.execute(
        f"SELECT max(CAST(substr({column}, {len(prefix) + 1}) AS INTEGER)) FROM {table}"
    ).fetchone()
    return (row[0] if row and row[0] is not None else 0) + 1


def upsert_stars(con: duckdb.DuckDBPyConnection, sources: Table, id_column: str) -> dict[int, str]:
    """Insère les étoiles absentes ; rend {gaia_dr4_id: star_id}. Les identifiants existants
    ne changent jamais."""
    existing = dict(con.execute("SELECT gaia_dr4_id, star_id FROM stars").fetchall())
    n = _next_id(con, "stars", "star_id", "ST-")
    rows = []
    for row in sources:
        gid = int(row[id_column])
        if gid in existing:
            continue
        sid = f"ST-{n:06d}"
        n += 1
        existing[gid] = sid
        rows.append(
            [
                sid,
                gid,
                _f(row["ra"]),
                _f(row["dec"]),
                _f(row["pmra"]) if "pmra" in row.colnames else None,
                _f(row["pmdec"]) if "pmdec" in row.colnames else None,
                _f(row["parallax"]) if "parallax" in row.colnames else None,
                _f(row["phot_g_mean_mag"]) if "phot_g_mean_mag" in row.colnames else None,
            ]
        )
    if rows:
        con.executemany("INSERT INTO stars VALUES (?, ?, ?, ?, ?, ?, ?, ?)", rows)
    return {int(k): str(v) for k, v in existing.items()}


def register_candidates(
    con: duckdb.DuckDBPyConnection,
    campaign: Config,
    cols: CampaignColumns,
    cand_list: Table,
    star_ids: dict[int, str],
    schema: Schema,
    zero_point_jd: Callable[[], float],
) -> int:
    """Insère un candidat par ligne de la liste de campagne (une seule fois par étoile et campagne).

    Les unités des colonnes d'éphéméride sont vérifiées sur le schéma ; t0 est converti
    en BJD_TDB (`zero_point_jd` n'est appelé que si une colonne t0 est configurée).
    """
    name = campaign.require_str("name")
    table = campaign.require_str("query.table")
    for col in (cols.period, cols.duration):
        if col:
            schema.require_unit(table, col, DAY_UNITS)

    t0_bjd: list[float | None] = [None] * len(cand_list)
    if cols.t0:
        raw = np.array([_f(v) if _f(v) is not None else np.nan for v in cand_list[cols.t0]])
        conv = gaia_to_bjd_tdb(raw, zero_point_jd())
        t0_bjd = [None if math.isnan(v) else float(v) for v in conv]

    known = {
        sid
        for (sid,) in con.execute(
            "SELECT star_id FROM candidates WHERE campaign = ?", [name]
        ).fetchall()
    }
    n = _next_id(con, "candidates", "cand_id", "EH-")
    now = utcnow()
    rows = []
    for i, row in enumerate(cand_list):
        gid = int(row[cols.id_column])
        sid = star_ids.get(gid)
        if sid is None:
            raise RuntimeError(f"Source {gid} absente de gaia_source : impossible de l'enregistrer")
        if sid in known:
            continue
        known.add(sid)
        rows.append(
            [
                f"EH-{n:06d}",
                sid,
                name,
                campaign.get("source_ref", ""),
                _f(row[cols.period]) if cols.period else None,
                t0_bjd[i],
                _f(row[cols.depth]) if cols.depth else None,
                _f(row[cols.duration]) if cols.duration else None,
                "ingested",
                now,
                now,
            ]
        )
        n += 1
    if rows:
        con.executemany(
            "INSERT INTO candidates VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            rows,
        )
    return len(rows)


def campaign_stars(con: duckdb.DuckDBPyConnection, campaign: str) -> list[Star]:
    rows = con.execute(
        """
        SELECT DISTINCT s.star_id, s.gaia_dr4_id, s.ra, s.dec, s.pmra, s.pmdec, s.parallax,
               s.phot_g_mean_mag
        FROM stars s JOIN candidates c USING (star_id)
        WHERE c.campaign = ? ORDER BY s.star_id
        """,
        [campaign],
    ).fetchall()
    return [Star(*r) for r in rows]


def tic_rows(table: Table) -> list[TicRow]:
    out = []
    for row in table:
        tic = _i(row["ID"])
        ra, dec = _f(row["ra"]), _f(row["dec"])
        if tic is None or ra is None or dec is None:
            continue
        disp = row["disposition"] if "disposition" in row.colnames else None
        out.append(
            TicRow(
                tic_id=tic,
                ra=ra,
                dec=dec,
                gaia_mag=_f(row["GAIAmag"]) if "GAIAmag" in row.colnames else None,
                gaia_dr2_id=_i(row["GAIA"]) if "GAIA" in row.colnames else None,
                disposition=None if disp is None or np.ma.is_masked(disp) else str(disp),
            )
        )
    return out


def write_crossmatch(
    con: duckdb.DuckDBPyConnection, run: Run, star_id: str, matches: Sequence[Match]
) -> str:
    con.executemany(
        "INSERT INTO crossmatch VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        [
            [star_id, m.tic_id, m.method, m.sep_arcsec, m.delta_mag, m.rank, m.flag, run.run_id]
            for m in matches
        ],
    )
    return overall_flag(matches)


def mark_status(con: duckdb.DuckDBPyConnection, campaign: str, star_id: str, status: str) -> None:
    con.execute(
        "UPDATE candidates SET status = ?, updated_at = ? WHERE campaign = ? AND star_id = ?",
        [status, utcnow(), campaign, star_id],
    )
