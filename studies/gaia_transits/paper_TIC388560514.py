"""Scientific report (PDF) on the Gaia DR4 transit candidates and on TIC 388560514.

Every number in the report is read by this script from the project database
(data/results/exohunter.duckdb, opened read-only), the cached Gaia/TESS/catalogue files and the
files in reports/; none is typed by hand. The text describing the methods is written here; the
formulas match the code they cite (file names are given in the report).

Output: reports/paper_TIC388560514/paper.typ (Typst source), paper.pdf, depth_comparison.png.
Needs the `report` extra (Typst compiler): uv sync --extra report.
Usage: EXOHUNTER_OFFLINE=1 python studies/gaia_transits/paper_TIC388560514.py
"""

from __future__ import annotations

import csv
import glob
import json
import math
import subprocess
import sys
import time
from collections import Counter
from datetime import UTC, datetime
from importlib.metadata import version
from pathlib import Path
from typing import Any

import duckdb
import numpy as np
import yaml
from astropy.table import Table

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "transit_astrometry"))
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
from catalogue_check import TARGETED_RADIUS, VARIABILITY_CATALOGUES, targeted_vizier, tic_record  # noqa: E402
from common import adql  # noqa: E402
from compare_community import REFERENCE, read_reference, selected_for_full_vetting  # noqa: E402
from rv_scatter_check import MJ_PER_MSUN, m2_of  # noqa: E402

from exohunter.ingest.tess import SCIENCE_COL_MAX, SCIENCE_COL_MIN, SCIENCE_ROW_MAX, SCIENCE_ROW_MIN  # noqa: E402

ROOT = HERE.parents[1]
REPORTS = ROOT / "reports"
OUT = REPORTS / "paper_TIC388560514"
DB = ROOT / "data/results/exohunter.duckdb"
TEX = ROOT / "data/raw/arxiv/2612.03385/aa62746-26.tex"
CAMPAIGN = "gaia_dr4_new_362"
CAND, TIC, SID = "EH-000387", 388560514, 2008099972007162368
REPO = "https://github.com/Ath0ms38/exoplanet-chaser"
OTHER_REPO = "https://github.com/shikharsehgal1/tess-gaia-dr4-candidates"
CATALOGS = {
    "exofop_toi": "ExoFOP TOI",
    "exofop_ctoi": "ExoFOP CTOI",
    "exoplanet_eu": "exoplanet.eu",
    "gaia_dr4_known_system": "Gaia DR4 known_system",
    "simbad": "SIMBAD (5″)",
    "tess_eb": "TESS eclipsing binaries",
    "vsx": "VSX (AAVSO)",
}
STATUS = {"no_match": "not found", "error": "query failed"}
BLUE, ORANGE, GREY, INK, MUTED = "#257de0", "#f47230", "#bdbdbd", "#191919", "#666666"


# ---------------------------------------------------------------- formatting helpers


def esc(s: object) -> str:
    """Text → Typst markup (special characters escaped)."""
    out = str(s)
    for ch in ("\\", "#", "$", "*", "_", "@", "<", ">", "[", "]", "`", "~"):
        out = out.replace(ch, "\\" + ch)
    return out.replace("//", "\\/\\/")


def num(x: float, nd: int = 2) -> str:
    """Number with a true minus sign."""
    s = f"{x:.{nd}f}"
    return s.replace("-", "−")


def pct(x: float, nd: int = 2) -> str:
    return num(100 * x, nd) + "%"


def pm(v: float, lo: float | None, hi: float | None, nd: int) -> str:
    """value ± err, or value (+hi/−lo) when the errors differ by more than 10 %."""
    if lo is None or hi is None or not (math.isfinite(lo) and math.isfinite(hi)):
        return num(v, nd)
    if abs(lo - hi) <= 0.1 * max(lo, hi):
        return f"{num(v, nd)} ± {num((lo + hi) / 2, nd)}"
    return f"{num(v, nd)} (+{num(hi, nd)}/−{num(lo, nd)})"


def table(
    headers: list[str], rows: list[list[str]], align: str | None = None, size: str = "8.5pt"
) -> str:
    """Typst table with rules above and below the header (cells are already Typst markup)."""
    n = len(headers)
    al = align or ("left," + " right," * (n - 1))
    cells = ", ".join(f"[*{h}*]" for h in headers)
    body = ",\n  ".join(", ".join(f"[{c}]" for c in r) for r in rows)
    return (
        f"#block(breakable: false)[#text(size: {size})[#table(columns: {n}, align: ({al}), stroke: none,\n"
        f"  table.hline(stroke: 0.8pt), {cells}, table.hline(stroke: 0.5pt),\n  {body},\n"
        "  table.hline(stroke: 0.8pt))]]"
    )


def figure(
    path: str, caption: str, width: str = "100%", label: str = "", float_: bool = False
) -> str:
    lab = f" <{label}>" if label else ""
    place = ", placement: auto" if float_ else ""
    return f'#figure(image("{path}", width: {width}), caption: [{caption}]{place}){lab}'


def git_version() -> str:
    try:
        h = subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True
        ).stdout.strip()
        dirty = subprocess.run(
            ["git", "status", "--porcelain", "--", "src"], cwd=ROOT, capture_output=True, text=True
        ).stdout.strip()
        return h + (" (src/ modified)" if dirty else "")
    except OSError:
        return "unknown"


# ---------------------------------------------------------------- inputs


def connect() -> duckdb.DuckDBPyConnection:
    for _ in range(20):
        try:
            return duckdb.connect(str(DB), read_only=True)
        except duckdb.IOException:
            time.sleep(15)
    raise SystemExit("database locked")


def metrics(con: duckdb.DuckDBPyConnection, cand: str) -> dict[tuple[str, str], tuple]:
    rows = con.execute(
        "select test, name, value, err_lo, err_hi, verdict, notes, run_id, code_version "
        "from metrics_latest where cand_id = ?",
        [cand],
    ).fetchall()
    return {(r[0], r[1]): r[2:] for r in rows}


def verdicts(con: duckdb.DuckDBPyConnection, cand: str) -> dict[str, str]:
    rows = con.execute(
        "select test, any_value(verdict) from metrics_latest where cand_id = ? group by test",
        [cand],
    ).fetchall()
    return {r[0]: r[1] for r in rows}


def sample_counts() -> dict[str, int]:
    """Counts of the rebuilt list of 362 (same computation as studies/make_list_362.py)."""
    from make_list_362 import TRANSITS, ids_between

    tex = TEX.read_text()
    known = ids_between(tex, r"\label{appendix_table_planets}", r"\section{Sources excluded")
    excluded = ids_between(tex, r"\label{app:spectroscopic_false_positives}", r"\end{tabular}")
    tab = Table.read(glob.glob(str(TRANSITS / "*.vot"))[0])
    col = next(c for c in tab.colnames if c.lower() == "source_id")
    transit = {int(x) for x in tab[col]}
    new = transit - known
    final = new - excluded
    listed = {
        int(x) for x in (ROOT / "data/reference/gaia_dr4_new_362.csv").read_text().split()[1:]
    }
    assert listed == final, "data/reference/gaia_dr4_new_362.csv differs from the rebuilt list"
    return {
        "transit": len(transit),
        "known": len(known),
        "known_in_table": len(known & transit),
        "new": len(new),
        "excluded": len(excluded),
        "final": len(final),
    }


def star_rows(sid: int) -> tuple[dict[str, float], dict[str, float], str, int]:
    gs = adql(
        f"SELECT ruwe, bp_rp, phot_bp_mean_mag, phot_rp_mean_mag FROM gaiadr4.gaia_source "
        f"WHERE source_id = {sid}",
        f"dossier_gaia_source_{sid}",
    )
    ap = adql(
        f"SELECT teff_gspphot, logg_gspphot, mh_gspphot, radius_flame, mass_flame "
        f"FROM gaiadr4.ap_xp WHERE source_id = {sid}",
        f"dossier_ap_xp_{sid}",
    )
    vpt = adql(
        f"SELECT num_in_transit FROM gaiadr4.vari_planetary_transit WHERE source_id = {sid}",
        f"dossier_vpt_{sid}",
    )
    cid = adql(
        f"SELECT gaia_candidate_id FROM gaiadr4.gaia_exoplanet_candidates WHERE source_id = {sid}",
        f"dossier_cand_{sid}",
    )
    return (
        {k: float(gs[k][0]) for k in gs.colnames},
        {k: float(ap[k][0]) for k in ap.colnames},
        str(cid["gaia_candidate_id"][0]),
        int(vpt["num_in_transit"][0]),
    )


def rv_calibration(err_lo: float, err_hi: float, ratio: float) -> dict[str, float]:
    """Confirmed planet hosts (rv_scatter_calibration.py cache) with similar per-epoch errors."""
    f = glob.glob(str(ROOT / "data/raw/gaia/study_gaia362_rv_calib/*.vot"))[0]
    t = Table.read(f)

    def col(name: str) -> np.ndarray:
        c = t[name]
        return np.ma.filled(np.ma.asarray(c, dtype=float), np.nan)

    sd, er, n = (
        col("rv_std_dev_robust"),
        col("rv_mean_of_errors_robust"),
        col("rv_nb_stat_transits_robust"),
    )
    ok = (n >= 3) & np.isfinite(sd) & np.isfinite(er)
    r = sd / er
    s = ok & (er >= err_lo) & (er < err_hi)
    return {
        "n_all": int(ok.sum()),
        "median_all": float(np.median(r[ok])),
        "n": int(s.sum()),
        "median": float(np.median(r[s])),
        "n_above": int((r[s] >= ratio).sum()),
    }


def close_neighbours(
    path: str, ra: float, dec: float, g_target: float, radius: float, min_frac: float
) -> list[tuple[float, float, float]]:
    """Gaia DR4 neighbours within `radius` arcsec adding at least `min_frac` of the target's G flux:
    (separation, ΔG, flux fraction), from the cached cone used by gaia_transit_check.py."""
    t = Table.read(ROOT / path, format="votable")
    sid = np.asarray(
        t["SOURCE_ID"] if "SOURCE_ID" in t.colnames else t["source_id"], dtype=np.int64
    )
    g = np.asarray(t["phot_g_mean_mag"], dtype=float)
    cosd = math.cos(math.radians(dec))
    sep = 3600 * np.hypot(
        (np.asarray(t["ra"], float) - ra) * cosd, np.asarray(t["dec"], float) - dec
    )
    frac = 10 ** (-0.4 * (g - g_target))
    keep = (sid != SID) & (sep < radius) & np.isfinite(g) & (frac >= min_frac)
    return [
        (float(a), float(b - g_target), float(c))
        for a, b, c in zip(sep[keep], g[keep], frac[keep], strict=True)
    ]


def versions() -> list[tuple[str, str]]:
    pk = (
        "numpy",
        "scipy",
        "astropy",
        "astroquery",
        "wotan",
        "transitleastsquares",
        "batman-package",
        "emcee",
        "triceratops",
        "leo-vetter",
        "duckdb",
        "pyarrow",
        "matplotlib",
        "typst",
    )
    out = []
    for p in pk:
        try:
            out.append((p, version(p)))
        except Exception:
            out.append((p, "not installed"))
    return out


# ---------------------------------------------------------------- figure


def depth_figure(px: dict[str, Any], g: dict[str, Any], out: Path) -> dict[str, float]:
    """Central TESS depth by method (same time window), with the depth expected from Gaia G."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    tc = px["TIC 388560514"]
    lc_names = {
        "QLP:KSPSAP_FLUX_SML": "QLP, small aperture",
        "QLP:KSPSAP_FLUX": "QLP, optimal aperture",
        "QLP:KSPSAP_FLUX_LAG": "QLP, large aperture",
        "QLP:SAP_FLUX": "QLP, raw flux (SAP)",
    }
    rows = [(lc_names[k], *tc["light_curves"][k]["combined"], "lc") for k in lc_names]
    for k, v in tc["pixel_depth"].items():
        variant, s = k.split(", sigma")
        rows.append((f"pixels, {variant}, PSF width {s} px", v[0], v[1], "px"))
    ref = tc["light_curves"]["QLP:KSPSAP_FLUX"]["combined"]
    ratio, rerr = g["depth"]["ratio_G_TESS"], g["depth"]["ratio_err"]
    exp = ref[0] * ratio
    exp_err = exp * math.hypot(rerr / ratio, ref[1] / ref[0])
    fig, ax = plt.subplots(figsize=(6.6, 3.6), dpi=200)
    ax.axvspan(100 * (exp - exp_err), 100 * (exp + exp_err), color=GREY, alpha=0.45, lw=0)
    ax.axvline(100 * exp, color=MUTED, lw=1)
    ys = np.arange(len(rows))[::-1]
    for y, (_, v, e, kind) in zip(ys, rows, strict=True):
        c = BLUE if kind == "lc" else ORANGE
        ax.errorbar(
            100 * v, y, xerr=100 * e, fmt="o", ms=5, color=c, ecolor=c, elinewidth=1.5, capsize=0
        )
    ax.set_yticks(ys, [r[0] for r in rows], fontsize=7.5)
    ax.set_xlabel("central TESS transit depth (%), |Δt| < 0.3 T14", fontsize=8)
    ax.tick_params(axis="x", labelsize=8)
    ax.grid(axis="x", color="#e6e6e6", lw=0.6)
    ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.text(
        100 * (exp - exp_err) - 0.01,
        len(rows) - 0.6,
        "expected from\nthe Gaia G depth",
        fontsize=7,
        color=MUTED,
        ha="right",
        va="center",
    )
    from matplotlib.lines import Line2D

    ax.legend(
        handles=[
            Line2D([], [], marker="o", ls="", color=BLUE, label="light curve"),
            Line2D([], [], marker="o", ls="", color=ORANGE, label="pixel-level PSF model"),
        ],
        fontsize=7,
        loc="lower right",
        frameon=False,
    )
    ax.set_ylim(-0.7, len(rows) + 0.3)
    fig.tight_layout()
    fig.savefig(out)
    plt.close(fig)
    return {"expected": exp, "expected_err": exp_err, "ref": ref[0], "ref_err": ref[1]}


def tess_fold_figure(payload: Path, out: Path) -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    d = json.loads(payload.read_text())
    fig, ax = plt.subplots(figsize=(6.6, 3.0), dpi=200)
    ax.plot(d["x_hours"], d["y"], ".", ms=2.5, alpha=0.35, color=BLUE, label="TESS QLP, 30 min")
    ax.plot(d["bx"], d["by"], "-o", ms=3, lw=1.5, color=ORANGE, label="binned median")
    ax.set_xlabel("hours from mid-transit", fontsize=8)
    ax.set_ylabel("relative flux", fontsize=8)
    ax.tick_params(labelsize=8)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(loc="lower left", fontsize=7, frameon=False)
    fig.tight_layout()
    fig.savefig(out)
    plt.close(fig)


# ---------------------------------------------------------------- document


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    th = yaml.safe_load((ROOT / "configs/thresholds.yaml").read_text())
    tv, td, tc_, tg_ = th["vet_tess"], th["detect"], th["characterize"], th["vet_gaia"]

    # --- campaign-level numbers
    sc = sample_counts()
    quick = list(csv.DictReader((REPORTS / "gaia362_quick_tess_check.csv").open()))
    status = Counter(r["status"] for r in quick)
    seen = [r for r in quick if r["status"] == "seen by TESS"]
    alias = Counter(float(r["alias"]) for r in seen)
    ref = read_reference()
    their_kept = {t for t, r in ref.items() if r["kept_in_paper"] == "1"}
    their_final = {t for t, r in ref.items() if r["in_final_list"] == "1"}
    their_examined = {t for t, r in ref.items() if r["examined"] == "1"}
    seen_tics = {int(float(r["tic"])) for r in seen}
    seen1 = [r for r in seen if float(r["alias"]) == 1.0]
    seen1_oe = [r for r in seen1 if r.get("odd_even") == "pass" and r.get("secondary") == "no"]
    sel = selected_for_full_vetting()
    tex = TEX.read_text()

    con = connect()
    cand_of = dict(
        con.execute(
            "select x.tic_id, c.cand_id from candidates c join crossmatch_latest x using (star_id) "
            "where c.campaign = ? and x.rank = 1",
            [CAMPAIGN],
        ).fetchall()
    )
    rv = {
        int(r["tic"]): r for r in csv.DictReader((REPORTS / "gaia362_gaia_rv_scatter.csv").open())
    }

    # --- the 7 stars
    seven = []
    for r in sorted(sel, key=lambda r: float(r["gaia_period"])):
        t = int(float(r["tic"]))
        c = cand_of[t]
        m, v = metrics(con, c), verdicts(con, c)
        failed = sorted(k for k, x in v.items() if x == "fail")
        rp = m.get(("transit_fit", "Rp_rjup"))
        b = m.get(("transit_fit", "b"))
        rvr = rv.get(t, {})
        ratio = (
            float(rvr["rv_std_robust"]) / float(rvr["rv_err_mean"])
            if rvr.get("rv_std_robust") and rvr.get("rv_err_mean")
            else math.nan
        )
        in_paper = str(r["source_id"]) in tex
        seven.append(
            {
                "tic": t,
                "cand": c,
                "sid": r["source_id"],
                "p": float(r["gaia_period"]),
                "snr": float(r["tess_snr"]),
                "rp": rp[0] if rp else math.nan,
                "b": b[0] if b else math.nan,
                "failed": failed,
                "rv_ratio": ratio,
                "rv_err": float(rvr.get("rv_err_mean") or "nan"),
                "in_paper": in_paper,
                "pixels": v.get("source_psf", "not_applicable"),
            }
        )

    # --- the target
    m = metrics(con, CAND)
    v387 = verdicts(con, CAND)

    def M(test: str, name: str) -> tuple[float, float | None, float | None]:
        x = m[(test, name)]
        return (
            float(x[0]),
            (None if x[1] is None else float(x[1])),
            (None if x[2] is None else float(x[2])),
        )

    def F(test: str, name: str, nd: int) -> str:
        return pm(*M(test, name), nd)

    cand = con.execute(
        "select s.ra, s.dec, s.parallax, s.phot_g_mean_mag from candidates c join stars s using (star_id) where c.cand_id = ?",
        [CAND],
    ).fetchone()
    assert cand is not None
    ra, dec, plx, gmag = (float(x) for x in cand)
    nov = con.execute(
        "select catalog, status from novelty_latest where cand_id = ? order by catalog", [CAND]
    ).fetchall()
    con.close()
    gs, ap, gaia_cid, num_in = star_rows(SID)
    g = json.loads((REPORTS / "gaia_epochs_TIC388560514.json").read_text())
    px = json.loads((REPORTS / "pixel_depth_TIC388560514.json").read_text())
    tri = list(csv.DictReader((REPORTS / "triceratops_EH-000387.csv").open()))
    fpp = np.array([float(r["FPP"]) for r in tri])
    nfpp = np.array([float(r["NFPP"]) for r in tri])
    scen = {k[5:]: np.mean([float(r[k]) for r in tri]) for k in tri[0] if k.startswith("prob_")}
    qlp = list(csv.DictReader((REPORTS / "qlp_depth_check_TIC388560514.csv").open()))
    eph_rows = list(csv.DictReader((REPORTS / "gaia_epochs_TIC388560514_ephemeris.csv").open()))
    rvt = rv[TIC]
    rv_ratio = float(rvt["rv_std_robust"]) / float(rvt["rv_err_mean"])
    rv_err = float(rvt["rv_err_mean"])
    cal = rv_calibration(0.75 * rv_err, 1.25 * rv_err, rv_ratio)
    dfig = depth_figure(px, g, OUT / "depth_comparison.png")
    tess_fold_figure(ROOT / "data/derived" / CAND / "tess_fold.json", OUT / "tess_fold.png")
    fold_png = "tess_fold.png"
    nb = g["neighbours"]
    bands, eph, dep, vpt = g["bands"], g["ephemeris"], g["depth"], g["vpt"]
    cl = g["sensitivity_clean"]
    hp = px["HAT-P-25"]
    hv = [x[0] for x in hp["pixel_depth"].values()]
    tvals = [x[0] for x in px["TIC 388560514"]["pixel_depth"].values()]
    pdc = hp["light_curves"]["SPOC:PDCSAP_FLUX"]["combined"]
    sec_px = px["TIC 388560514"]["sectors"]

    # numbers used several times
    rho_fit = M("transit_fit", "rho_star_fit")
    rho_cat = M("density_mismatch", "rho_star_catalog")
    teq = M("transit_fit", "Teq")
    dist_pc = 1000.0 / plx
    n_tr = int(M("guided_search", "n_transits")[0])
    first, last = eph_rows[0], eph_rows[-1]
    nb_txt = " and ".join(
        f"a star at {num(sep, 1)}″ (ΔG = {num(dg, 2)}, {pct(fr, 0)})"
        for sep, dg, fr in close_neighbours(nb["file"], ra, dec, gmag, 21.0, 0.05)
    )
    gsrc, apsrc = esc("gaia_source"), esc("ap_xp")
    cov = tess_coverage(ra, dec)
    cov_in = [c for c in cov if c["inside"]]
    cov_out = [c for c in cov if not c["inside"]]
    authors = sorted(
        {
            str(a)
            for a in Table.read(ROOT / "data/raw/mast/tess_products" / f"tic{TIC}.vot")["author"]
        }
    )
    ticrec = tic_record(TIC)
    exo = json.loads((ROOT / "data/raw/catalogues/exofop_target" / f"{TIC}.txt").read_bytes())
    fu = {k: len(exo.get(k) or []) for k in ("imaging", "spectroscopy", "time_series", "notes")}
    fu_txt = (
        "no follow-up imaging, spectroscopy, time series or notes"
        if not any(fu.values())
        else ", ".join(f"{v} {k.replace('_', ' ')}" for k, v in fu.items())
    )
    toi_snap, n_toi, n_ctoi = toi_near(ra, dec, 10.0)
    vz = targeted_vizier(TIC, ra, dec)
    vz_target = {
        k: [r for r in v if r.get("TIC") == str(TIC) or float(r["_r"]) < 1.0] for k, v in vz.items()
    }
    vz_empty = [VARIABILITY_CATALOGUES[k] for k, v in vz.items() if not v]
    green = vz_target["J/MNRAS/522/29"]
    atlas = vz["J/AJ/156/241"]
    simbad60 = list(
        csv.DictReader(
            (ROOT / "data/raw/catalogues/simbad_cone60" / f"{TIC}.txt").read_text().splitlines()
        )
    )
    vclass = adql(
        f"SELECT * FROM gaiadr4.vari_classifier_result WHERE source_id = {SID}",
        "study_catalogue_vari_classifier_result",
    )
    ap_rows = {(r["window_half_d"], r["baseline_degree"]): {} for r in qlp}
    for r in qlp:
        ap_rows[(r["window_half_d"], r["baseline_degree"])][r["flux_column"]] = (
            float(r["central_depth"]),
            float(r["central_depth_err"]),
        )
    ap_sig = [
        (d["KSPSAP_FLUX_LAG"][0] - d["KSPSAP_FLUX_SML"][0])
        / math.hypot(d["KSPSAP_FLUX_LAG"][1], d["KSPSAP_FLUX_SML"][1])
        for d in ap_rows.values()
    ]
    exp_txt, exp_err_txt = pct(dfig["expected"]), pct(dfig["expected_err"])
    depth_caption = f"Central TESS depth of TIC {TIC} from the QLP light curves (blue) and the pixel-level model (orange; neighbour fluxes fixed or free, PSF width −0.15, 0 and +0.15 px from the fitted value). Grey band: TESS depth expected from the Gaia G depth, {exp_txt} ± {exp_err_txt}."
    code_text = "\n".join(
        f.read_text()
        for d in ("src", "studies")
        for f in (ROOT / d).rglob("*.py")
        if f.name != Path(__file__).name
    )
    n_mod = "–".join(
        str(x)
        for x in sorted(
            {min(s["n_stars_modelled"] for s in sec_px), max(s["n_stars_modelled"] for s in sec_px)}
        )
    )
    q_ref = px["TIC 388560514"]["light_curves"]["QLP:KSPSAP_FLUX"]["combined"][0]
    n_deeper = sum(x > q_ref for x in tvals)

    def qrange(col: str, key: str) -> str:
        v = [float(r[key]) for r in qlp if r["flux_column"] == col]
        e = [float(r[key + "_err"]) for r in qlp if r["flux_column"] == col]
        lo, hi = pct(min(v)), pct(max(v))
        return (
            f"{lo}–{hi} (σ ≈ {pct(float(np.mean(e)))})"
            if lo != hi
            else f"{lo} (σ ≈ {pct(float(np.mean(e)))})"
        )

    qlp_names = {
        "KSPSAP_FLUX_SML": "small aperture",
        "KSPSAP_FLUX": "optimal aperture",
        "KSPSAP_FLUX_LAG": "large aperture",
        "SAP_FLUX": "raw flux (SAP)",
    }
    qlp_txt = "; ".join(f"{n} {qrange(c, 'central_depth')}" for c, n in qlp_names.items())
    qlp_shoulder = "+" + qrange("KSPSAP_FLUX", "shoulder").replace(" (", ", ").rstrip(")")
    target_named = SID and str(SID) in tex
    their7_seen = len(their_kept & seen_tics)

    # ------------------------------------------------------------ tables
    names = {
        "rp_too_large": "too large",
        "secondary_eclipse": "secondary eclipse",
        "leo_false_positive": "LEO false positive",
        "leo_false_alarm": "LEO false alarm",
        "odd_even": "odd/even",
        "v_shape": "V shape",
        "density_mismatch": "density",
        "centroid_offset": "centroid",
    }
    rows7 = []
    for s in seven:
        rows7.append(
            [
                str(s["tic"]),
                num(s["p"], 3),
                num(s["snr"], 0),
                num(s["rp"], 2),
                num(s["b"], 2),
                esc(", ".join(names.get(f, f) for f in s["failed"]) or "–"),
                esc(s["pixels"]),
                num(s["rv_ratio"], 1) if math.isfinite(s["rv_ratio"]) else "–",
            ]
        )
    seven_tab = table(
        ["TIC", "P (d)", "SNR", "R#sub[p] (R#sub[J])", "b", "failed", "PSF", "RV s/ε"],
        rows7,
        align="left, right, right, right, right, left, left, right",
        size="8pt",
    )
    passing = [s for s in seven if not s["failed"]]
    in_paper = [s for s in passing if s["in_paper"]]
    star_tab = table(
        ["", "Value", "Source"],
        [
            ["RA, Dec (J2017.5)", f"{ra:.6f}°, {num(dec, 6)}°", gsrc],
            ["G, BP − RP", f"{num(gmag, 3)}, {num(gs['bp_rp'], 3)}", gsrc],
            ["parallax", f"{num(plx, 3)} mas ({dist_pc:.0f} pc)", gsrc],
            ["RUWE", num(gs["ruwe"], 3), gsrc],
            [
                "T#sub[eff], log g, [M/H]",
                f"{ap['teff_gspphot']:.0f} K, {num(ap['logg_gspphot'], 2)}, {num(ap['mh_gspphot'], 2)}",
                apsrc + " (GSP-Phot)",
            ],
            [
                "R#sub[★], M#sub[★]",
                f"{num(ap['radius_flame'], 3)} R#sub[☉], {num(ap['mass_flame'], 3)} M#sub[☉]",
                apsrc + " (FLAME)",
            ],
        ],
        align="left, left, left",
    )
    fit_tab = table(
        ["Parameter", "Value"],
        [
            ["P (d)", F("transit_fit", "period", 6)],
            ["T#sub[0] (BJD#sub[TDB])", F("transit_fit", "t0", 4)],
            ["R#sub[p]/R#sub[★]", F("transit_fit", "rp", 4)],
            ["b", F("transit_fit", "b", 2)],
            ["a/R#sub[★]", F("transit_fit", "a_rs", 2)],
            ["i (°)", F("transit_fit", "inc", 2)],
            ["T#sub[14] (h)", F("transit_fit", "t14", 2)],
            ["ρ#sub[★] (g cm#super[−3])", pm(*rho_fit, 2)],
            ["R#sub[p] (R#sub[J])", F("transit_fit", "Rp_rjup", 3)],
            ["a (au)", F("transit_fit", "a_au", 4)],
            ["T#sub[eq] (K)", pm(*teq, 0)],
        ],
    )
    sd = M("secondary_eclipse", "depth_secondary")
    vet_tab = table(
        ["Test", "Result", "Value"],
        [
            ["odd/even", v387["odd_even"], f"{num(M('odd_even', 'sigma')[0], 2)} σ"],
            [
                "secondary, phase 0.5",
                v387["secondary_eclipse"],
                f"{pm(sd[0] * 1e6, sd[1] * 1e6, sd[2] * 1e6, 0)} ppm ({num(M('secondary_eclipse', 'sigma')[0], 2)} σ)",
            ],
            [
                "secondary, all phases",
                v387["secondary_eclipse"],
                f"{num(M('secondary_eclipse', 'scan_sigma')[0], 1)} (limit {num(tv['secondary_scan_max_sigma'], 0)})",
            ],
            ["V shape", v387["v_shape"], num(M("v_shape", "ingress_ratio")[0], 2)],
            ["LEO-Vetter FA / FP", f"{v387['leo_false_alarm']} / {v387['leo_false_positive']}", ""],
            [
                "centroid offset",
                v387["centroid_offset"],
                f"{num(M('centroid_offset', 'offset_arcsec')[0], 1)}″ ({num(M('centroid_offset', 'sigma')[0], 1)} σ, {int(M('centroid_offset', 'n_transits')[0])} transits)",
            ],
            [
                "PSF localisation",
                v387["source_psf"],
                f"target best of {int(M('source_psf', 'n_hypotheses')[0])}, Δχ² = {num(M('source_psf', 'delta_chi2')[0], 1)}"
                if M("source_psf", "best_is_target")[0] == 1.0
                else "a neighbour is best",
            ],
            [
                "density vs FLAME",
                v387["density_mismatch"],
                f"{num(M('density_mismatch', 'sigma')[0], 2)} σ",
            ],
            [
                "R#sub[p] < 2 R#sub[J]",
                v387["rp_too_large"],
                f"lower bound {num(M('rp_too_large', 'Rp_rjup_lower')[0], 2)} R#sub[J]",
            ],
            [
                "P#sub[TESS]/P#sub[Gaia]",
                v387["period_alias"],
                num(M("period_alias", "ratio")[0], 5),
            ],
        ],
        align="left, left, left",
    )
    band_tab = table(
        ["Band", "N#sub[in]", "Δχ²", "$kappa$", "error scale"],
        [
            [
                b,
                str(bands[b]["n_in"]),
                num(bands[b]["dchi2_transit"], 1),
                pm(bands[b]["k"], bands[b]["k_err"], bands[b]["k_err"], 2),
                num(bands[b]["err_inflation"], 2),
            ]
            for b in ("G", "BP", "RP", "TESS")
        ],
    )
    thr_tab = table(
        ["Section", "Key", "Value"],
        [
            [esc(sec), esc(k), esc(v) + ("" if k in code_text else " (unused)")]
            for sec in ("detect", "vet_tess", "characterize")
            for k, v in th[sec].items()
        ],
        align="left, left, left",
        size="7.5pt",
    )
    not_found = [CATALOGS.get(c, c) for c, s_ in nov if c != "summary" and s_ == "no_match"]
    other = [
        f"{CATALOGS.get(c, c)}: {STATUS.get(s_, s_)}"
        for c, s_ in nov
        if c != "summary" and s_ != "no_match"
    ]
    scen_txt = ", ".join(
        f"{k} {pct(v, 1)}" for k, v in sorted(scen.items(), key=lambda kv: -kv[1])[:4]
    )
    sh = sec_px
    first_utc, last_utc = first["mid_utc_geocentric"][:10], last["mid_utc_geocentric"][:10]

    # ------------------------------------------------------------ funnel
    n_nolc = status.get("no TESS light curve", 0)
    n_err = sum(v for k, v in status.items() if k.startswith("TESS: error"))
    n_read = sc["final"] - n_nolc - n_err
    n_mid = {"final": 0, "alias": 0}
    for r in seen1_oe:
        x = ref.get(int(float(r["tic"])))
        if x is None or x["examined"] != "1":
            continue
        if x["in_final_list"] == "1" or x["in_ctoi_list"] == "1":
            n_mid["final"] += 1
        elif float(x["best_alias"] or "nan") != 1.0:
            n_mid["alias"] += 1
    n_paper_ex = len(in_paper)
    funnel_tab = table(
        ["Step", "Kept", "Removed"],
        [
            ["Gaia DR4 `vari_planetary_transit`", str(sc["transit"]), ""],
            ["not a known planet or candidate", str(sc["new"]), f"{sc['known_in_table']} known"],
            ["not rejected by Binnenfeld et al.", str(sc["final"]), f"{sc['excluded']} rejected"],
            [
                "TESS light curve available",
                str(n_read),
                f"{n_nolc} without TESS light curve, {n_err} unreadable",
            ],
            [
                "TESS dip at $P_G$, $P_G slash 2$ or $2 P_G$",
                str(len(seen)),
                f"{status.get('absent', 0)} absent, {status.get('inconclusive', 0)} inconclusive",
            ],
            [
                "dip at $P_G$ itself",
                str(alias[1.0]),
                f"{alias[2.0]} at $2 P_G$, {alias[0.5]} at $P_G slash 2$",
            ],
            [
                "no odd/even difference, no secondary",
                str(len(seen1_oe)),
                f"{len(seen1) - len(seen1_oe)} with odd/even difference or secondary",
            ],
            [
                "not already kept by the other analysis",
                str(len(sel)),
                f"{n_mid['final']} in its final list, {n_mid['alias']} at another period there",
            ],
            [
                "passes every vetting test",
                str(len(passing)),
                f"{len(sel) - len(passing)} failed a test (Sect. 2.4)",
            ],
            [
                "not already shown by Binnenfeld et al.",
                str(len(passing) - n_paper_ex),
                f"{n_paper_ex} shown as example there",
            ],
        ],
        align="left, right, left",
    )

    # ------------------------------------------------------------ text
    D: list[str] = []
    w = D.append
    title = f"TIC {TIC}: a Gaia DR4 transiting giant-planet candidate recovered in TESS"
    w(
        f"""#set document(title: "{title}", author: "Ath0ms38")
#set page(paper: "a4", margin: (x: 2.1cm, y: 2.3cm), numbering: "1",
  header: context if counter(page).get().first() > 1 [#set text(8pt, fill: rgb("{MUTED}")); TIC {TIC} ({gaia_cid})])
#set text(font: "New Computer Modern", size: 10pt, lang: "en")
#set par(justify: true, leading: 0.6em, spacing: 0.9em)
#set heading(numbering: "1.1")
#show heading.where(level: 1): set text(size: 12pt)
#show heading.where(level: 2): set text(size: 10.5pt)
#set math.equation(numbering: "(1)")
#show figure.caption: set text(size: 8.5pt)
#show link: set text(fill: rgb("{BLUE}"))
#set table(inset: (x: 5pt, y: 3pt))

#align(center)[
  #text(size: 15pt, weight: "bold")[{esc(title)}]
  #v(0.4em)
  Ath0ms38 #h(0.6em)·#h(0.6em) #link("{REPO}")[github.com/Ath0ms38/exoplanet-chaser] #h(0.6em)·#h(0.6em) {datetime.now(UTC):%d %B %Y}
]

#block(inset: (x: 1.2cm))[#text(size: 9pt)[*Abstract.* We checked the {sc["final"]} new Gaia DR4 transit candidates (Binnenfeld et al. 2026) against TESS and narrowed them down to one star not yet studied: TIC {TIC} (Gaia DR4 {SID}, {esc(gaia_cid)}). TESS shows {n_tr} transits of this G = {num(gmag, 1)}, {num(ap["teff_gspphot"], 0)} K dwarf, with P = {num(eph["P"], 7)} ± {num(eph["P_err"], 7)} d from Gaia and TESS combined. The transit fit gives R#sub[p] = {F("transit_fit", "Rp_rjup", 2)} R#sub[J], and the signal passes every vetting test we ran. The Gaia epoch photometry shows the transit on the star itself, {num(dep["ratio_G_TESS"], 2)} ± {num(dep["ratio_err"], 2)} times deeper than in TESS. The mass is not measured.]]
"""
    )

    w(
        """= Data
*Gaia DR4* (ESA archive): `vari_planetary_transit` (period, epoch, depth, duration), `gaia_source`, `ap_xp` (GSP-Phot, FLAME), `all_source_rvs`, `gaia_exoplanet_candidates`, and the epoch photometry of the target (bulk-download files). Gaia times are barycentric TCB days from JD 2455197.5, converted with `astropy.time`: $t_"BJD,TDB" = "TDB"(2455197.5 + t_"Gaia")$.

*TESS* (MAST): SPOC, TESS-SPOC and QLP light curves, and TESScut pixel cut-outs (Brasseur et al. 2019). Gaia sources are matched to the TIC through their Gaia DR2 identifier, or by position after propagating the DR4 position to J2000."""
    )

    w(
        f"""= From {sc["transit"]} Gaia signals to one star
{funnel_tab}

== The sample
The list of new candidates is not an archive column; we rebuilt it from the paper's tables. Of the {sc["transit"]} transit signals, {sc["known_in_table"]} are known planets or previously reported candidates and {sc["excluded"]} are rejected in the paper, which leaves {sc["final"]}, as in the paper. Gaia depths are converted from mmag with $delta_G = 1 - 10^(-0.4 Delta m slash 1000)$.

== Quick TESS search <triage>
For each star, all TESS light curves are stitched, each sector is detrended with a biweight filter (`wotan`, Hippke et al. 2019; window 0.5 d) and binned to 10 min, with noise $sigma = 1.4826 dot "median"(|f - "median"(f)|)$. Box least squares (`astropy`) runs within ±0.3 % of $P_G$, $P_G slash 2$ and $2 P_G$, for durations of 0.6, 1 and 1.5 times the Gaia duration $D$, with the phase free. The best $"SNR" = delta slash sigma_delta$ is compared with the value the Gaia depth predicts,
$ "SNR"_"exp" = delta_G / sigma sqrt(N_"bin" D / P_G). $
A dip is *seen* if SNR ≥ 10 and *absent* if SNR < 7 although SNR#sub[exp] ≥ 20; anything else is inconclusive. For the seen dips we compare the odd and even depths and search for a secondary eclipse at all phases.

{len(seen)} stars show a dip. Of the {alias[2.0]} at $2 P_G$, most are eclipsing binaries whose two eclipses Gaia folded together. We keep the {alias[1.0]} at $P_G$, of which {len(seen1_oe)} show no odd/even difference and no secondary eclipse.

== Overlap with an independent analysis <sel>
A public analysis of the same sample ({link_md(OTHER_REPO)}) examined {len(their_examined)} stars, kept {len(their_final)} in its final list and is preparing a paper on {len(their_kept)} of them; we see all {their7_seen} in TESS. Of our {len(seen1_oe)} stars, {n_mid["final"]} are in its final list and {n_mid["alias"]} are found there at 3 or 1/3 times the Gaia period; we did not pursue these. The other {len(sel)} were examined there but not kept, and go through our full vetting. The rule is in `studies/gaia_transits/compare_community.py` and the other analysis's lists are saved in `{REFERENCE.relative_to(ROOT)}`.

TIC {TIC} is one of them. The other code stopped on it with an error ("attempt to get argmax of an empty sequence"): it keeps a transit only if it holds more than 5 points, and 30-min data hold at most 4 or 5 within this transit. Its paper says one star "could not be processed". We reported this on GitHub (issue \\#1).

== Full vetting of the {len(sel)} stars <tests>
Each star runs through our pipeline (`src/exohunter/`); thresholds are in Appendix A.

*Detection.* Biweight detrending per sector (window $max(0.5 "d", 3 D)$, transits masked in a second pass). Box search within ±{num(100 * td["alias_window_frac"], 0)} % of $k P_G$, $k in {{1 slash 3, 1 slash 2, 1, 2, 3}}$, with $delta = tilde(f)_"out" - macron(f)_"in"$ and $sigma_delta = sigma_"out" slash sqrt(n_"in")$; a detection needs SNR ≥ {td["min_snr"]} over ≥ {td["min_transits"]} transits. An independent Transit Least Squares search (Hippke & Heller 2019) replaces the period if it finds a stronger unrelated one (SDE ≥ {num(td["full_min_sde"], 0)}).

*Odd/even.* $Delta_s = delta_"odd" - delta_"even"$ per sector, weighted mean with weights $sigma_s^(-2)$, error inflated by $sqrt(chi^2_"red")$; fail above {num(tv["odd_even_max_sigma"], 0)} σ.

*Secondary eclipse.* Box at phase 0.5 (fail above {num(tv["secondary_max_sigma"], 0)} σ) and a scan of all phases: $"median"("SNR"_k) sqrt(m) slash 1.2533 slash s$ over $m ≥ 3$ orbits, $s$ being the same statistic at 60 random phases; fail above {num(tv["secondary_scan_max_sigma"], 0)} (calibrated on known planets and false positives).

*Shape.* Trapezoid fit (`scipy`): fail if ingress + egress > {tv["vshape_max_ratio"]} T#sub[14]. LEO-Vetter flux tests (Kunimoto et al. 2025) with default thresholds.

*Pixels* (TESScut). Difference image $Delta I = I_"out" - I_"in"$ per transit (in: $|Delta t| < D slash 2$; out: $0.75 D < |Delta t| < 1.5 D$). Centroid test: flux-weighted centroid of $Delta I$ as a sky offset from the Gaia position; fail if > {num(tv["centroid_min_offset_arcsec"], 0)}″ and > {num(tv["centroid_max_sigma"], 0)} σ. PSF test: the stacked $Delta I$ is fitted with a Gaussian PSF on the target and, in turn, on every Gaia DR4 neighbour within {num(tg_["neighbour_radius_arcsec"], 0)}″ bright enough to cause the dip ($Delta G ≤ min({tv["psf_neighbour_max_dmag"]}, -2.5 log_10 delta + 0.5)$); fail if a neighbour fits better by $Delta chi^2 ≥ {num(tv["psf_dchi2_fail"], 0)}$, inconclusive if target and neighbour cannot be separated.

*Transit fit.* `batman` (Kreidberg 2015) sampled with `emcee` (Foreman-Mackey et al. 2013; {tc_["mcmc_walkers"]} walkers, {tc_["mcmc_steps"]} steps, {tc_["mcmc_burn"]} burn-in), quadratic limb darkening as $(q_1, q_2)$ (Kipping 2013), supersampled over the exposure. Free: $T_0, P, k = R_p slash R_star, b, log_10 rho_star, q_1, q_2$, uniform priors, Gaussian likelihood; medians with 16th–84th percentiles. Then
$ a / R_star = ((G rho_star P^2) / (3 pi))^(1 slash 3), quad T_14 = P / pi arcsin(sqrt((1+k)^2 - b^2) / (a slash R_star sin i)), quad T_"eq" = T_"eff" sqrt(R_star / (2a)) (1 - A)^(1 slash 4), $
with $A = {tc_["albedo"]}$ and $R_star$, $M_star$ from FLAME. Fail if $rho_star$ differs from $M_star slash R_star^3$ by > {num(tc_["density_max_sigma"], 0)} σ, or if the lower bound of $R_p$ exceeds {num(tc_["rp_max_rjup"], 0)} R#sub[J].

*Gaia radial velocities.* Excess scatter $s_"ex" = sqrt(s^2 - epsilon^2)$ from the robust scatter $s$ and mean error $epsilon$ of `all_source_rvs`. A companion of mass $M_2$ gives $K = (2 pi G slash P)^(1 slash 3) M_2 slash (M_1 + M_2)^(2 slash 3)$ and a scatter of about $K slash sqrt(2)$ at random phases.

{seven_tab}
SNR: quick TESS search. PSF: PSF test. RV s/ε: Gaia velocity scatter over mean error.

A centroid offset or a secondary eclipse points to an eclipsing binary on or near the star; "too large" means R#sub[p] > 2 R#sub[J]. Only {" and ".join(f"TIC {s['tic']}" for s in passing)} pass every test. {" ".join(f"TIC {s['tic']} is one of the examples in Binnenfeld et al. (2026)." for s in in_paper)} {"" if target_named else f"TIC {TIC} does not appear in that paper. "}This leaves TIC {TIC}."""
    )

    w(
        f"""= TIC {TIC} = {esc(gaia_cid)}
== Star and data
{star_tab}

Gaia reports P = {num(vpt["period"], 6)} d, a {num(vpt["duration_d"] * 24, 2)} h duration and a {num(vpt["depth_mmag"], 1)} mmag ({pct(vpt["depth_frac"])}) depth, from {num_in} in-transit measurements (G, BP and RP together). TESS observed the star in sectors {", ".join(str(c["sector"]) for c in cov_in)} ({cov_in[0]["year"]}–{cov_in[-1]["year"]}), in {num(cov_in[0]["exp_s"] / 60, 0)}-min full-frame images only; MAST holds {", ".join(authors)} light curves, no SPOC or TESS-SPOC ones. Sectors {" and ".join(str(c["sector"]) for c in cov_out)} also point there, but the star falls on CCD columns {" and ".join(f"{c['col']:.0f}" for c in cov_out)}, beyond the last science column ({SCIENCE_COL_MAX}).

== Detection and transit fit
The box search finds P = {F("guided_search", "period", 6)} d with SNR = {num(M("guided_search", "snr")[0], 1)} over {n_tr} transits; TLS, without any Gaia input, finds P = {num(M("tls_search", "period")[0], 6)} d (SDE = {num(M("tls_search", "sde")[0], 1)}).

{figure(fold_png, f"TESS QLP light curve of TIC {TIC} folded on the TESS period.", label="fold")}

#grid(columns: (1fr, 1.3fr), gutter: 12pt, [{fit_tab}], [{vet_tab}])

The stellar density from the transit, {pm(*rho_fit, 2)} g cm#super[−3], matches FLAME ({num(rho_cat[0], 2)} g cm#super[−3]). TRICERATOPS (Giacalone et al. 2021), with the Gaia DR4 neighbours missing from the TIC added at their positions ($T$ from $G$ and $G_"BP" - G_"RP"$, Stassun et al. 2019) and a 30-min exposure, gives over five runs FPP = $1 - (P_"TP" + P_"PTP" + P_"DTP")$ = {num(fpp.mean(), 3)} ± {num(fpp.std(ddof=1), 3)} and NFPP = $P_"NTP" + P_"NEB" + P_"NEBx2P"$ = {num(nfpp.mean(), 4)} ± {num(nfpp.std(ddof=1), 4)}; main scenarios: {scen_txt}. Validation would need FPP < {tv["triceratops_fpp_max"]} and NFPP < {tv["triceratops_nfpp_max"]}.

== Gaia epoch photometry
With the TESS shape ($k$, $a slash R_star$, $b$) fixed, each band $X$ is modelled as
$ F_X (t) = F_0 [1 - kappa_X (1 - m_X (t))], $
$m_X$ being the `batman` model with Claret limb darkening for band $X$ (VizieR VI/154 for Gaia, J/A+A/600/A30 for TESS). $F_0$ and $kappa_X$ come from linear least squares ($kappa_X = 1$: TESS depth), errors scaled by $sqrt(chi^2_"red")$. Period and epoch come from a joint χ² grid over all bands; a transit $n$ cycles away has uncertainty $sqrt(sigma_(T_0)^2 + n^2 sigma_P^2 + 2 n "cov"(P, T_0))$.

{band_tab}
N#sub[in]: epochs within $T_14 slash 2$ of the joint ephemeris.

The transit is clear in G; BP and RP agree with each other ({num(dep["chroma_k_sigma"], 1)} σ). Joint ephemeris: P = {num(eph["P"], 7)} ± {num(eph["P_err"], 7)} d, T#sub[0] = {num(eph["T0"], 5)} ± {num(eph["T0_err"], 5)} BJD#sub[TDB]. A second minimum of the grid (Δχ² = {", ".join(num(x["dchi2"], 1) for x in eph["minima"] if x["dchi2"] > 0)}) comes from {sum(cl["removed"]["G"].values())} G epochs with acquisition flag bit 4096 and disappears without them. Transits from {first_utc} to {last_utc} are predicted to ±{num(float(first["mid_sigma_min"]), 1)}–{num(float(last["mid_sigma_min"]), 1)} min.

{figure("../gaia_epochs_TIC388560514.png", "Gaia DR4 epoch photometry (G, BP, RP) and TESS data folded on the joint ephemeris. k in the panel titles is $kappa$. Open circles: epochs with acquisition flag bit 4096.", width="88%", label="gaia", float_=True)}

== Gaia versus TESS depth
After limb darkening and 30-min smearing, the G transit is {num(dep["ratio_G_TESS"], 2)} ± {num(dep["ratio_err"], 2)} times deeper than in TESS ({num(cl["depth"]["ratio_G_TESS"], 2)} ± {num(cl["depth"]["ratio_err"], 2)} without the flagged epochs). Extra TESS dilution of {pct(dep["extra_dilution"], 0)} ± {pct(dep["extra_dilution_err"], 0)} would explain it and give R#sub[p] = {num(dep["Rp_rjup_corrected"], 2)} ± {num(dep["Rp_rjup_corrected_err"], 2)} R#sub[J].

The field is crowded: Gaia DR4 stars within 21″ add {pct(nb["ratio_1px"], 0)} of the target's G flux, mostly {nb_txt}. QLP scales each light curve to the TIC magnitude without measuring contamination (Huang et al. 2020). Central depth per QLP flux: {qlp_txt}. The depth grows with aperture size (large vs small: {num(min(ap_sig), 1)}–{num(max(ap_sig), 1)} σ, errors taken as independent), and the detrended flux rises just outside the transit ({qlp_shoulder}).

A Gaussian-PSF model of the TESScut images including every Gaia DR4 star down to ΔT = 7 ({n_mod} stars per sector; `pixel_depth.py`) recovers {pct(min(hv))}–{pct(max(hv))} for HAT-P-25 (SPOC: {pct(pdc[0])}). For TIC {TIC}, whose neighbours within 2.5 px hold {num(sh[0]["neighbour_flux_ratio_within_2p5px"], 1)} times its flux, it gives {pct(min(tvals))}–{pct(max(tvals))} depending on the PSF width (@depthfig): {n_deeper} of {len(tvals)} variants are deeper than QLP, but the spread equals the gap. The difference is not explained; the Gaia depth rests on {bands["G"]["n_in"]} in-transit G epochs.

{figure("depth_comparison.png", depth_caption, width="88%", label="depthfig")}

== Gaia radial velocities
{int(float(rvt["n_epochs"]))} epochs, robust scatter {num(float(rvt["rv_std_robust"]), 1)} km s#super[−1], mean error {num(rv_err, 1)} km s#super[−1]. Taken alone, the excess implies about {num(m2_of(math.sqrt(2) * float(rvt["excess_rms"]), float(rvt["m1"]), float(rvt["period"])) * MJ_PER_MSUN, 0)} M#sub[J]. But {cal["n_above"]} of {cal["n"]} confirmed planet hosts of Binnenfeld et al. with similar errors (±25 %) have a ratio at least as large, so the test does not separate planets from stellar companions at this brightness.

== Previous identifications
Not in {", ".join(esc(x) for x in not_found)}{("; " + esc("; ".join(other))) if other else ""}. {"No" if n_toi == 0 else n_toi} TOI and {"no" if n_ctoi == 0 else n_ctoi} CTOI within 10′ (ExoFOP lists of {toi_snap}); the ExoFOP page lists {fu_txt}. No SIMBAD entry (nearest within 60″: {"; ".join(f"{esc(r['main_id'])} ({esc(r['otype'])}) at {float(r['sep']):.0f}″" for r in simbad60)}). Gaia DR4 lists no eclipsing-binary or non-single-star solution; its variability classifier gives "{esc(str(vclass["classifier_best_class_name"][0]))}" (probability {num(float(vclass["classifier_best_class_prob"][0]), 2)}). No entry within {TARGETED_RADIUS:.0f}″ in: {esc("; ".join(vz_empty))}.{(" ATLAS lists the neighbour at " + f"{float(atlas[0]['_r']):.1f}″" + " as a variable of class " + chr(34) + esc(atlas[0].get("Class", "")) + chr(34) + ".") if atlas else ""}{(" Green et al. (2023) scored it " + f"{float(green[0]['Score']):.2f}" + " in their ellipsoidal-binary search (not a candidate).") if green else ""}

The TIC gives T = {num(float(ticrec["Tmag"]), 2)}, no TESS priority (not in the Candidate Target List) and no contamination ratio. This is within the range of the QLP faint-star search of sectors 1–26 (T < 13.5; Kunimoto et al. 2022), which did not report the star."""
    )

    w(
        f"""= Results
- The same transit is seen by Gaia and TESS: P = {num(eph["P"], 7)} ± {num(eph["P_err"], 7)} d, T#sub[14] = {F("transit_fit", "t14", 2)} h.
- Flat-bottomed, no odd/even difference, no secondary eclipse; stellar density consistent with FLAME.
- The TESS signal is centred on the target, and Gaia sees the transit on the star itself, with consistent BP and RP depths.
- R#sub[p] = {F("transit_fit", "Rp_rjup", 2)} R#sub[J] (TESS) or {num(dep["Rp_rjup_corrected"], 2)} ± {num(dep["Rp_rjup_corrected_err"], 2)} R#sub[J] (Gaia depth), T#sub[eq] ≈ {num(teq[0], 0)} K.
- Open: the mass (a brown dwarf or low-mass star of the same size is not excluded), the Gaia/TESS depth difference, the crowded field, and NFPP above the validation limit. No follow-up observation exists; the candidate has not been submitted to ExoFOP.

#heading(numbering: none)[Software]
{", ".join(f"{esc(p)} {esc(v)}" for p, v in versions())}. All numbers are generated by `studies/gaia_transits/paper_TIC388560514.py` from the pipeline database and data files (code {esc(git_version())}).

#heading(numbering: none)[References]
#text(size: 8.5pt)[
- Binnenfeld A. et al. 2026, A&A, arXiv:2612.03385
- Brasseur C. E. et al. 2019, ASCL:1905.007 (Astrocut)
- Claret A. 2017, A&A 600, A30; Claret A. 2019, VizieR VI/154
- Foreman-Mackey D. et al. 2013, PASP 125, 306
- Giacalone S. et al. 2021, AJ 161, 24
- Green M. J. et al. 2023, MNRAS 522, 29
- Hippke M. & Heller R. 2019, A&A 623, A39; Hippke M. et al. 2019, AJ 158, 143
- Huang C. X. et al. 2020, RNAAS 4, 204
- Kipping D. 2013, MNRAS 435, 2152
- Kreidberg L. 2015, PASP 127, 1161
- Kunimoto M. et al. 2022, ApJS 259, 33
- Kunimoto M. et al. 2025, AJ 170, 280
- Stassun K. G. et al. 2019, AJ 158, 138
]

#pagebreak(weak: true)
#heading(numbering: none)[Appendix A. Thresholds]
From `configs/thresholds.yaml` (version {th["version"]}{", frozen" if th["frozen"] else ", not yet frozen"}).

{thr_tab}
"""
    )

    src = "\n\n".join(D)
    (OUT / "paper.typ").write_text(src)
    import typst

    typst.compile(str(OUT / "paper.typ"), output=str(OUT / "paper.pdf"), root=str(REPORTS))
    print(f"written: {(OUT / 'paper.pdf').relative_to(ROOT)}")


def tess_coverage(ra: float, dec: float) -> list[dict[str, Any]]:
    """Sectors whose TESScut covers the position, with the star's CCD column/row (cached cut-outs)."""
    import io
    import zipfile

    from astropy.io import fits
    from astropy.wcs import WCS

    sectors = json.loads(
        next(
            (ROOT / "data/raw/mast/tesscut_sectors").glob(f"{ra:.6f}__{dec:.6f}-????????????.json")
        ).read_text()
    )["results"]
    out = []
    for r in sectors:
        sec = int(r["sector"])
        f = next(
            (ROOT / "data/raw/mast/tesscut").glob(
                f"s{sec:04d}_{ra:.6f}__{dec:.6f}_*px-????????????.zip"
            )
        )
        with zipfile.ZipFile(f) as z:
            raw = z.read(next(n for n in z.namelist() if n.endswith(".fits")))
        with fits.open(io.BytesIO(raw)) as h:
            x, y = WCS(h[2].header).all_world2pix([[ra, dec]], 0)[0]
            col = h[1].header["1CRV4P"] + float(x)
            row = h[1].header["2CRV4P"] + float(y)
            t = np.asarray(h[1].data["TIME"], dtype=float)
            exp_s = float(np.nanmedian(np.diff(t))) * 86400
            year = int(str(h[0].header["DATE-OBS"])[:4])
        inside = (
            SCIENCE_COL_MIN <= col <= SCIENCE_COL_MAX and SCIENCE_ROW_MIN <= row <= SCIENCE_ROW_MAX
        )
        out.append(
            {"sector": sec, "col": col, "row": row, "exp_s": exp_s, "year": year, "inside": inside}
        )
    return out


def toi_near(ra: float, dec: float, radius_arcmin: float) -> tuple[str, int, int]:
    """Snapshot date and number of TOIs and CTOIs within radius of the position (cached ExoFOP lists)."""
    import astropy.units as u
    import pandas as pd
    from astropy.coordinates import SkyCoord

    c0 = SkyCoord(ra * u.deg, dec * u.deg)
    counts = []
    snap = ""
    for kind in ("toi", "ctoi"):
        f = sorted((ROOT / "data/raw/exofop" / kind).glob("*.csv"))[-1]
        snap = f.stem
        d = pd.read_csv(f, comment="#", low_memory=False)
        rac = next(c for c in d.columns if c.lower().startswith("ra"))
        dec_c = next(c for c in d.columns if c.lower().startswith("dec"))
        if d[rac].dtype == object:
            cc = SkyCoord(d[rac].astype(str), d[dec_c].astype(str), unit=(u.hourangle, u.deg))
        else:
            cc = SkyCoord(d[rac].values * u.deg, d[dec_c].values * u.deg)
        counts.append(int((cc.separation(c0).arcmin < radius_arcmin).sum()))
    return snap, counts[0], counts[1]


def link_md(url: str) -> str:
    return f'#link("{url}")[{esc(url.removeprefix("https://"))}]'


if __name__ == "__main__":
    main()
