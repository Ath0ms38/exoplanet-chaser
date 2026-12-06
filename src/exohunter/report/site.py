"""Module 11 : dossiers par candidat, tableau de bord et exports (fichiers statiques, sans serveur).

Toutes les valeurs affichées viennent de la base ; les textes d'agents ne sont montrés que
s'ils ont passé le vérificateur de chiffres, et leurs marqueurs sont remplacés par le code.
"""

from __future__ import annotations

import csv
import datetime as dt
import json
import math
from collections.abc import Sequence
from pathlib import Path
from typing import Any

import duckdb
from jinja2 import Environment, PackageLoader, select_autoescape

from exohunter.agents import verifier

MODULE_NAMES = {
    "ingest": "Données",
    "detect": "Détection dans TESS (module 3)",
    "vet_tess": "Tests TESS (module 4)",
    "vet_gaia": "Tests Gaia DR4 (module 5)",
    "characterize": "Caractérisation (module 6)",
    "phase0": "Phase 0",
}
MODULE_ORDER = ["ingest", "detect", "vet_tess", "vet_gaia", "characterize", "phase0"]
KEY_TESTS = [
    "guided_search",
    "odd_even",
    "secondary_eclipse",
    "centroid_offset",
    "rv_fold",
    "photocenter_fold",
    "chromatic",
    "rp_too_large",
]


def fmt(x: float | None, digits: int = 6) -> str:
    if x is None or (isinstance(x, float) and not math.isfinite(x)):
        return "—"
    return f"{x:.{digits}g}"


def fmt_value(v: dict[str, Any]) -> str:
    s = fmt(v["value"], 4)
    if v["value"] is not None and v["err_lo"] is not None and v["err_hi"] is not None:
        s += f" (−{fmt(v['err_lo'], 2)}/+{fmt(v['err_hi'], 2)})"
    if v["unit"] and v["unit"] != "frac":
        s += f" {v['unit']}"
    return s


def _env() -> Environment:
    env = Environment(
        loader=PackageLoader("exohunter.report", "templates"),
        autoescape=select_autoescape(["html", "j2"]),
    )
    env.globals.update(fmt=fmt, fmt_value=fmt_value, module_names=MODULE_NAMES)
    return env


def _dicts(con: duckdb.DuckDBPyConnection, sql: str, params: Sequence[Any]) -> list[dict[str, Any]]:
    cur = con.execute(sql, list(params))
    names = [d[0] for d in cur.description]
    return [dict(zip(names, r, strict=True)) for r in cur.fetchall()]


SUMMARY_SQL = """
SELECT c.cand_id, c.campaign, c.star_id, s.gaia_dr4_id, c.period_in, c.t0_in, c.duration_in,
       x.tic_id, x.flag AS xm_flag, v.final_status, v.rule_version,
       sc.p_planet, sc.p_interval_lo AS p_lo, sc.p_interval_hi AS p_hi, sc.model_version,
       n.status AS novelty
FROM candidates c JOIN stars s USING (star_id)
LEFT JOIN (SELECT * FROM crossmatch_latest WHERE rank = 1) x ON x.star_id = c.star_id
LEFT JOIN verdicts_latest v ON v.cand_id = c.cand_id
LEFT JOIN scores_latest sc ON sc.cand_id = c.cand_id
LEFT JOIN (SELECT * FROM novelty_latest WHERE catalog = 'summary') n ON n.cand_id = c.cand_id
WHERE c.campaign = ? ORDER BY c.cand_id
"""


def metric_value(
    con: duckdb.DuckDBPyConnection, cand_id: str, test: str, name: str
) -> float | None:
    row = con.execute(
        "SELECT value FROM metrics_latest WHERE cand_id = ? AND test = ? AND name = ?",
        [cand_id, test, name],
    ).fetchone()
    return None if row is None else row[0]


def tests_for(
    con: duckdb.DuckDBPyConnection, cand_id: str
) -> list[tuple[str, list[dict[str, Any]]]]:
    rows = _dicts(
        con,
        "SELECT module, test, name, value, err_lo, err_hi, unit, verdict, notes, figure_path, run_id "
        "FROM metrics_latest WHERE cand_id = ? ORDER BY module, test, name",
        [cand_id],
    )
    by: dict[str, dict[str, dict[str, Any]]] = {}
    for r in rows:
        t = by.setdefault(r["module"], {}).setdefault(
            r["test"],
            {
                "test": r["test"],
                "verdict": r["verdict"],
                "notes": r["notes"],
                "values": [],
                "figure": None,
                "runs": set(),
            },
        )
        t["runs"].add(r["run_id"])
        if r["name"] == "verdict":
            t["verdict"], t["notes"] = r["verdict"], r["notes"] or t["notes"]
        else:
            t["values"].append(r)
        if r["figure_path"]:
            t["figure"] = r["figure_path"]
    order = sorted(by, key=lambda m: MODULE_ORDER.index(m) if m in MODULE_ORDER else 99)
    return [(m, list(by[m].values())) for m in order]


def figure_specs(
    root: Path, modules: list[tuple[str, list[dict[str, Any]]]]
) -> list[dict[str, Any]]:
    titles = {
        "tess_fold": "Courbe TESS repliée (détendancée)",
        "gaia_fold": "Photométrie G de Gaia repliée",
    }
    out = []
    for _, tests in modules:
        for t in tests:
            if not t["figure"]:
                continue
            path = root / t["figure"]
            if not path.exists():
                continue
            d = json.loads(path.read_text())
            data = [
                {
                    "x": d["x_hours"],
                    "y": d["y"],
                    "mode": "markers",
                    "type": "scattergl",
                    "name": "mesures",
                    "marker": {"size": 3, "opacity": 0.35},
                },
                {
                    "x": d["bx"],
                    "y": d["by"],
                    "mode": "lines+markers",
                    "type": "scatter",
                    "name": "médiane par classe",
                },
            ]
            layout = {
                "xaxis": {"title": "heures depuis le milieu du transit"},
                "yaxis": {"title": "flux relatif"},
                "margin": {"t": 20, "r": 10},
                "paper_bgcolor": "rgba(0,0,0,0)",
                "plot_bgcolor": "rgba(0,0,0,0)",
                "legend": {"orientation": "h"},
            }
            out.append({"title": titles.get(path.stem, path.stem), "data": data, "layout": layout})
    return out


def write_site(
    con: duckdb.DuckDBPyConnection, root: Path, campaign: str, out_dir: Path
) -> dict[str, Any]:
    env = _env()
    now = dt.datetime.now(dt.UTC).strftime("%Y-%m-%d %H:%M UTC")
    (out_dir / "candidates").mkdir(parents=True, exist_ok=True)
    (out_dir / "exports").mkdir(parents=True, exist_ok=True)
    plotly_js = out_dir / "plotly.min.js"
    if not plotly_js.exists():
        from plotly.offline import get_plotlyjs

        plotly_js.write_text(get_plotlyjs())
    cands = _dicts(con, SUMMARY_SQL, [campaign])
    dossier = env.get_template("dossier.html.j2")
    rows = []
    for c in cands:
        modules = tests_for(con, c["cand_id"])
        agents = _dicts(
            con,
            "SELECT agent, text, verified, problems, model FROM agent_texts WHERE cand_id = ? "
            "QUALIFY row_number() OVER (PARTITION BY agent ORDER BY created_at DESC) = 1 ORDER BY agent DESC",
            [c["cand_id"]],
        )
        for a in agents:
            a["rendered"] = verifier.render(a["text"], con) if a["verified"] else ""
        novelty = _dicts(
            con,
            "SELECT catalog, match_id, separation_arcsec, status, detail FROM novelty_latest WHERE cand_id = ? AND catalog <> 'summary' ORDER BY catalog",
            [c["cand_id"]],
        )
        runs = sorted({r for _, ts in modules for t in ts for r in t["runs"]})
        figures = figure_specs(root, modules)
        (out_dir / "candidates" / f"{c['cand_id']}.html").write_text(
            dossier.render(
                c=c,
                modules=modules,
                agents=agents,
                novelty=novelty,
                figures=figures,
                runs=runs,
                generated_at=now,
            )
        )
        verdicts = {t["test"]: t["verdict"] for _, ts in modules for t in ts}
        period = (
            metric_value(con, c["cand_id"], "guided_search", "period")
            if verdicts.get("guided_search") == "pass"
            else c["period_in"]
        )
        rows.append(
            {
                "cand_id": c["cand_id"],
                "status": c["final_status"] or "non_calcule",
                "p": c["p_planet"],
                "lo": c["p_lo"],
                "hi": c["p_hi"],
                "period": period,
                "rp": metric_value(con, c["cand_id"], "transit_fit", "Rp_rearth"),
                "novelty": c["novelty"],
                "tests": verdicts,
                "row": c,
            }
        )
    counts: dict[str, int] = {}
    for r in rows:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    (out_dir / "index.html").write_text(
        env.get_template("dashboard.html.j2").render(
            campaign=campaign,
            rows=rows,
            counts=sorted(counts.items()),
            key_tests=KEY_TESTS,
            generated_at=now,
        )
    )
    write_exports(con, rows, out_dir / "exports", campaign, now)
    return {"n": len(rows), "counts": counts}


def write_exports(
    con: duckdb.DuckDBPyConnection, rows: list[dict[str, Any]], out: Path, campaign: str, now: str
) -> None:
    with (out / "catalog.csv").open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(
            [
                "cand_id",
                "gaia_dr4_id",
                "tic_id",
                "status",
                "p_planet",
                "p_lo",
                "p_hi",
                "period_d",
                "Rp_rearth",
                "novelty",
                *KEY_TESTS,
            ]
        )
        for r in rows:
            c = r["row"]
            w.writerow(
                [
                    r["cand_id"],
                    c["gaia_dr4_id"],
                    c["tic_id"],
                    r["status"],
                    r["p"],
                    r["lo"],
                    r["hi"],
                    r["period"],
                    r["rp"],
                    r["novelty"],
                    *[r["tests"].get(t, "") for t in KEY_TESTS],
                ]
            )
    robust = [r for r in rows if r["status"] == "candidat_robuste" and r["novelty"] == "nouveau"]
    with (out / "ctoi_draft.csv").open("w", newline="") as fh:
        w = csv.writer(fh)
        # Format de dépôt ExoFOP CTOI : À VÉRIFIER sur le modèle officiel avant tout envoi manuel.
        w.writerow(
            [
                "tic_id",
                "period_d",
                "period_err_d",
                "epoch_bjd_tdb",
                "epoch_err_d",
                "depth_ppm",
                "depth_err_ppm",
                "duration_h",
                "rp_rearth",
                "cand_id",
                "note",
            ]
        )
        for r in robust:
            cid = r["cand_id"]

            def m(test: str, name: str, cid: str = cid) -> tuple[float | None, float | None]:
                row = con.execute(
                    "SELECT value, err_hi FROM metrics_latest WHERE cand_id = ? AND test = ? AND name = ?",
                    [cid, test, name],
                ).fetchone()
                return (None, None) if row is None else (row[0], row[1])

            p, pe = m("transit_fit", "period")
            t0, te = m("transit_fit", "t0")
            d, de = m("transit_fit", "depth_fit")
            dur, _ = m("guided_search", "duration")
            w.writerow(
                [
                    r["row"]["tic_id"],
                    p,
                    pe,
                    t0,
                    te,
                    d * 1e6 if d is not None else None,
                    de * 1e6 if de is not None else None,
                    dur * 24 if dur is not None else None,
                    r["rp"],
                    cid,
                    "exohunter Gaia DR4 x TESS; brouillon non soumis",
                ]
            )
    counts: dict[str, int] = {}
    for r in rows:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    lines = [
        "# Brouillon de note de recherche — exohunter",
        "",
        "> BROUILLON à relire par une personne. Aucune soumission automatique (ExoFOP, arXiv, Zenodo).",
        "> Tous les chiffres ci-dessous sont lus dans la base par le code ; aucun n'est rédigé par un modèle de langage.",
        "",
        f"Campagne : `{campaign}` — généré le {now}.",
        "",
        "## Bilan",
        "",
        "| Statut | Nombre |",
        "| --- | --- |",
        *[f"| {k} | {v} |" for k, v in sorted(counts.items())],
        "",
        "## Candidats robustes et nouveaux",
        "",
        "| Candidat | TIC | Gaia DR4 | Période (j) | Rp (R⊕) | p(planète) [intervalle] |",
        "| --- | --- | --- | --- | --- | --- |",
        *[
            f"| {r['cand_id']} | {r['row']['tic_id']} | {r['row']['gaia_dr4_id']} | {fmt(r['period'])} | {fmt(r['rp'], 3)} | "
            f"{fmt(r['p'], 2)} [{fmt(r['lo'], 2)}–{fmt(r['hi'], 2)}] |"
            for r in robust
        ],
        "",
        "## Méthode (à compléter)",
        "",
        "Pipeline exohunter : détection guidée dans TESS, tests de faux positifs TESS et Gaia DR4, ajustement",
        "batman + emcee, probabilité calibrée (gradient boosting, calibration isotone, intervalles de Venn-Abers).",
        "Les seuils sont ceux de `configs/thresholds.yaml` (version et empreinte dans la colonne `rule_version`).",
    ]
    (out / "note_draft.md").write_text("\n".join(lines) + "\n")
    (out / "ctoi_draft_LISEZMOI.txt").write_text(
        "ctoi_draft.csv est un BROUILLON.\n"
        "Format des colonnes : À VÉRIFIER sur le modèle officiel ExoFOP CTOI avant tout dépôt.\n"
        "Rien n'est envoyé automatiquement : le dépôt se fait à la main, après relecture.\n"
        "Lignes : candidats « candidat_robuste » dont la nouveauté vaut « nouveau ».\n"
    )
