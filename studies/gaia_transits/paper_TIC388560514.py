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
from compare_community import read_reference, selected_for_full_vetting  # noqa: E402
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
AUTHOR = "Thomas Debaty"
OTHER_REPO = "https://github.com/shikharsehgal1/tess-gaia-dr4-candidates"
CATALOGS = {
    "exofop_toi": "ExoFOP TOI",
    "exofop_ctoi": "ExoFOP CTOI",
    "exoplanet_eu": "exoplanet.eu",
    "gaia_dr4_known_system": "Gaia DR4 known_system",
    "simbad": "SIMBAD",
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


def tfig(tab: str, caption: str, label: str) -> str:
    """Table with a caption above it, numbered as Table n."""
    return f"#figure({tab.removeprefix('#')}, caption: [{caption}], kind: table) <{label}>"


def figure(
    path: str, caption: str, width: str = "100%", label: str = "", float_: bool = False
) -> str:
    lab = f" <{label}>" if label else ""
    place = ", placement: auto" if float_ else ""
    return f'#figure(image("{path}", width: {width}), caption: [{caption}]{place}){lab}'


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
    depth_caption = None  # built after the pixel-model numbers below
    n_mod = "–".join(
        str(x)
        for x in sorted(
            {min(s["n_stars_modelled"] for s in sec_px), max(s["n_stars_modelled"] for s in sec_px)}
        )
    )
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
    nov_cfg = yaml.safe_load((ROOT / "configs/default.yaml").read_text())["novelty"]
    veb = adql(
        f"SELECT * FROM gaiadr4.vari_eclipsing_binary WHERE source_id = {SID}",
        "study_catalogue_vari_eclipsing_binary",
    )
    nss = adql(
        f"SELECT solution_type, period, significance FROM gaiadr4.nss_two_body_orbit WHERE source_id = {SID}",
        "study_catalogue_nss_two_body_orbit",
    )

    def sect(name: str) -> list[str]:
        return [f"_{name}_", "", ""]

    params_tab = table(
        ["Parameter", "Value", "Source"],
        [
            sect("Star"),
            ["RA, Dec (J2017.5)", f"{ra:.6f}°, {num(dec, 6)}°", gsrc],
            ["G, BP − RP", f"{num(gmag, 3)}, {num(gs['bp_rp'], 3)}", gsrc],
            ["T", num(float(ticrec["Tmag"]), 3), "TIC"],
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
            ["ρ#sub[★] (g cm#super[−3])", num(rho_cat[0], 2), "FLAME"],
            sect("Gaia DR4 transit signal"),
            ["P (d)", num(vpt["period"], 6), esc("vari_planetary_transit")],
            [
                "depth",
                f"{num(vpt['depth_mmag'], 1)} mmag ({pct(vpt['depth_frac'])})",
                esc("vari_planetary_transit"),
            ],
            ["duration (h)", num(vpt["duration_d"] * 24, 2), esc("vari_planetary_transit")],
            ["in-transit measurements", str(num_in), esc("vari_planetary_transit")],
            sect("TESS transit fit"),
            ["P (d)", F("transit_fit", "period", 6), ""],
            ["T#sub[0] (BJD#sub[TDB])", F("transit_fit", "t0", 4), ""],
            ["R#sub[p]/R#sub[★]", F("transit_fit", "rp", 4), ""],
            ["b", F("transit_fit", "b", 2), ""],
            ["a/R#sub[★]", F("transit_fit", "a_rs", 2), ""],
            ["i (°)", F("transit_fit", "inc", 2), ""],
            ["T#sub[14] (h)", F("transit_fit", "t14", 2), ""],
            ["ρ#sub[★] (g cm#super[−3])", pm(*rho_fit, 2), ""],
            sect("Joint Gaia + TESS ephemeris"),
            ["P (d)", f"{num(eph['P'], 7)} ± {num(eph['P_err'], 7)}", ""],
            ["T#sub[0] (BJD#sub[TDB])", f"{num(eph['T0'], 5)} ± {num(eph['T0_err'], 5)}", ""],
            sect("Derived"),
            ["R#sub[p] (R#sub[J]), TESS depth", F("transit_fit", "Rp_rjup", 3), ""],
            [
                "R#sub[p] (R#sub[J]), Gaia G depth",
                f"{num(dep['Rp_rjup_corrected'], 2)} ± {num(dep['Rp_rjup_corrected_err'], 2)}",
                "",
            ],
            ["a (au)", F("transit_fit", "a_au", 4), ""],
            [f"T#sub[eq] (K), A = {tc_['albedo']}", pm(*teq, 0), ""],
        ],
        align="left, left, left",
    )

    sd = M("secondary_eclipse", "depth_secondary")
    fpp_ok = fpp.mean() < tv["triceratops_fpp_max"]
    nfpp_ok = nfpp.mean() < tv["triceratops_nfpp_max"]
    vet_tab = table(
        ["Test", "Value", "Pass if", "Result"],
        [
            [
                "odd/even depth",
                f"{num(M('odd_even', 'sigma')[0], 2)} σ",
                f"< {num(tv['odd_even_max_sigma'], 0)} σ",
                v387["odd_even"],
            ],
            [
                "secondary eclipse, phase 0.5",
                f"{pm(sd[0] * 1e6, sd[1] * 1e6, sd[2] * 1e6, 0)} ppm ({num(M('secondary_eclipse', 'sigma')[0], 2)} σ)",
                f"< {num(tv['secondary_max_sigma'], 0)} σ",
                v387["secondary_eclipse"],
            ],
            [
                "secondary eclipse, all phases",
                num(M("secondary_eclipse", "scan_sigma")[0], 1),
                f"< {num(tv['secondary_scan_max_sigma'], 0)}",
                v387["secondary_eclipse"],
            ],
            [
                "(ingress + egress) / T#sub[14]",
                num(M("v_shape", "ingress_ratio")[0], 2),
                f"< {tv['vshape_max_ratio']}",
                v387["v_shape"],
            ],
            ["LEO-Vetter false alarm", "", "default", v387["leo_false_alarm"]],
            ["LEO-Vetter false positive", "", "default", v387["leo_false_positive"]],
            [
                "centroid offset",
                f"{num(M('centroid_offset', 'offset_arcsec')[0], 1)}″, {num(M('centroid_offset', 'sigma')[0], 1)} σ ({int(M('centroid_offset', 'n_transits')[0])} transits)",
                f"≤ {num(tv['centroid_min_offset_arcsec'], 0)}″ or ≤ {num(tv['centroid_max_sigma'], 0)} σ",
                v387["centroid_offset"],
            ],
            [
                "PSF localisation",
                f"target best of {int(M('source_psf', 'n_hypotheses')[0])}, Δχ² = {num(M('source_psf', 'delta_chi2')[0], 1)}"
                if M("source_psf", "best_is_target")[0] == 1.0
                else "a neighbour is best",
                f"no neighbour better by Δχ² ≥ {num(tv['psf_dchi2_fail'], 0)}",
                v387["source_psf"],
            ],
            [
                "ρ#sub[★] transit vs FLAME",
                f"{num(M('density_mismatch', 'sigma')[0], 2)} σ",
                f"< {num(tc_['density_max_sigma'], 0)} σ",
                v387["density_mismatch"],
            ],
            [
                "R#sub[p] lower bound",
                f"{num(M('rp_too_large', 'Rp_rjup_lower')[0], 2)} R#sub[J]",
                f"< {num(tc_['rp_max_rjup'], 0)} R#sub[J]",
                v387["rp_too_large"],
            ],
            [
                "P#sub[TESS] / P#sub[Gaia]",
                num(M("period_alias", "ratio")[0], 5),
                f"1 ± {tc_['period_alias_rel_tol']}",
                v387["period_alias"],
            ],
            [
                "TRICERATOPS FPP",
                f"{num(fpp.mean(), 3)} ± {num(fpp.std(ddof=1), 3)}",
                f"< {tv['triceratops_fpp_max']}",
                "pass" if fpp_ok else "not validated",
            ],
            [
                "TRICERATOPS NFPP",
                f"{num(nfpp.mean(), 4)} ± {num(nfpp.std(ddof=1), 4)}",
                f"< {tv['triceratops_nfpp_max']}",
                "pass" if nfpp_ok else "not validated",
            ],
        ],
        align="left, left, left, left",
    )
    scen_txt = ", ".join(
        f"{k} {pct(v, 1)}" for k, v in sorted(scen.items(), key=lambda kv: -kv[1])[:4]
    )
    vet_caption = (
        f'Vetting of TIC {TIC}; methods in Sect. 2.4. TRICERATOPS (Giacalone et al. 2021): Gaia DR4 neighbours missing from the TIC added at their positions ($T$ from $G$ and $G_"BP" - G_"RP"$, Stassun et al. 2019), {num(cov_in[0]["exp_s"] / 60, 0)}-min exposure, mean ± standard deviation of {len(fpp)} runs; '
        f'FPP = $1 - (P_"TP" + P_"PTP" + P_"DTP")$, NFPP = $P_"NTP" + P_"NEB" + P_"NEBx2P"$. Most probable scenarios: {scen_txt}.'
    )

    radius = float(nov_cfg["match_radius_arcsec"])
    nov_d = dict(nov)
    simbad_r = float(nov_cfg["simbad_radius_arcsec"])
    cat_rows = [
        [esc(CATALOGS[c]), search, STATUS.get(nov_d[c], nov_d[c])]
        for c, search in (
            ("exoplanet_eu", f"TIC ID or {radius:.0f}″"),
            ("gaia_dr4_known_system", "source ID"),
        )
    ]
    cat_rows += [
        [
            f"ExoFOP TOI and CTOI lists ({toi_snap})",
            "10′",
            "none" if n_toi == n_ctoi == 0 else f"{n_toi} TOI, {n_ctoi} CTOI",
        ],
        ["ExoFOP target page", "TIC ID", "no follow-up data" if not any(fu.values()) else fu_txt],
        [
            "SIMBAD",
            f"{simbad_r:.0f}″, 60″",
            f"{STATUS.get(nov_d['simbad'], nov_d['simbad'])} within {simbad_r:.0f}″; "
            + (
                f"{len(simbad60)} other objects within 60″, nearest at {min(float(r['sep']) for r in simbad60):.0f}″"
                if simbad60
                else "none within 60″"
            ),
        ],
        [
            f"Gaia DR4 {esc('vari_eclipsing_binary')}",
            "source ID",
            "not found" if len(veb) == 0 else "listed",
        ],
        [
            f"Gaia DR4 {esc('nss_two_body_orbit')}",
            "source ID",
            "not found" if len(nss) == 0 else "listed",
        ],
        [
            f"Gaia DR4 {esc('vari_classifier_result')}",
            "source ID",
            f'class "{esc(str(vclass["classifier_best_class_name"][0]))}" (p = {num(float(vclass["classifier_best_class_prob"][0]), 2)})',
        ],
    ]
    # ExoFOP TOI/CTOI (21″) are covered by the 10′ search, TESS EB and VSX by the 30″ VizieR search
    assert {nov_d[c] for c in ("exofop_toi", "exofop_ctoi", "tess_eb", "vsx")} == {"no_match"}
    assert {"J/ApJS/258/16", "B/vsx"} <= set(vz)
    for k, v in vz.items():
        if not v:
            res = "not found"
        elif k == "J/MNRAS/522/29" and green:
            res = f"score {float(green[0]['Score']):.2f}"
        elif k == "J/AJ/156/241" and atlas:
            res = f'neighbour at {float(atlas[0]["_r"]):.1f}″, class "{esc(atlas[0].get("Class", ""))}"'
        else:
            res = f"{len(v)} source(s), nearest at {float(v[0]['_r']):.1f}″"
        cat_rows.append([esc(VARIABILITY_CATALOGUES[k]), f"{TARGETED_RADIUS:.0f}″", res])
    cat_tab = table(
        ["Catalogue", "Search", "Result"], cat_rows, align="left, left, left", size="8pt"
    )

    depth_caption = (
        f"Central TESS transit depth (|Δt| < 0.3 T#sub[14]) of TIC {TIC}. Blue: QLP light curves. "
        f"Orange: PSF model of the TESScut images including all Gaia DR4 stars down to ΔT = 7 ({n_mod} per sector), "
        f"neighbour fluxes grouped or free, PSF width −0.15, 0 and +0.15 px from the fitted value; the same model gives "
        f"{pct(min(hv))}–{pct(max(hv))} for HAT-P-25 (SPOC: {pct(pdc[0])}). Grey band: depth expected from the Gaia G depth, "
        f"{exp_txt} ± {exp_err_txt}. Large versus small QLP aperture: {num(min(ap_sig), 1)}–{num(max(ap_sig), 1)} σ (errors taken as independent)."
    )
    band_caption = "Gaia epoch photometry fitted with the TESS transit shape. N#sub[in]: epochs within $T_14 slash 2$ of the joint ephemeris; Δχ²: transit model versus constant flux; error scale: factor applied to the formal errors."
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
        ["Criterion", "N", "Rejected"],
        [
            ["Gaia DR4 transit signals", str(sc["transit"]), ""],
            ["Not a known planet or candidate", str(sc["new"]), f"{sc['known_in_table']} known"],
            ["Not rejected by Binnenfeld et al.", str(sc["final"]), f"{sc['excluded']} rejected"],
            [
                "TESS light curve available",
                str(n_read),
                f"{n_nolc} no light curve, {n_err} unreadable",
            ],
            [
                "TESS signal at $P_G$, $P_G slash 2$ or $2 P_G$",
                str(len(seen)),
                f"{status.get('absent', 0)} absent, {status.get('inconclusive', 0)} inconclusive",
            ],
            [
                "Signal at $P_G$",
                str(alias[1.0]),
                f"{alias[2.0]} at $2 P_G$, {alias[0.5]} at $P_G slash 2$",
            ],
            [
                "No odd/even difference, no secondary eclipse",
                str(len(seen1_oe)),
                f"{len(seen1) - len(seen1_oe)}",
            ],
            [
                "Not retained by the independent analysis",
                str(len(sel)),
                f"{n_mid['final']} retained, {n_mid['alias']} at $3 P_G$ or $P_G slash 3$",
            ],
            [
                "Passes all vetting tests",
                str(len(passing)),
                f"{len(sel) - len(passing)} (Table 2)",
            ],
            [
                "Not discussed by Binnenfeld et al.",
                str(len(passing) - n_paper_ex),
                f"{n_paper_ex}",
            ],
        ],
        align="left, right, left",
    )

    # ------------------------------------------------------------ text
    D: list[str] = []
    w = D.append
    title = f"TIC {TIC}: a Gaia DR4 transiting giant-planet candidate recovered in TESS"
    w(
        f"""#set document(title: "{title}", author: "{AUTHOR}")
#set page(paper: "a4", margin: (x: 2.1cm, y: 2.3cm), numbering: "1",
  header: context if counter(page).get().first() > 1 [#set text(8pt, fill: rgb("{MUTED}")); TIC {TIC} ({gaia_cid})])
#set text(font: "New Computer Modern", size: 10pt, lang: "en")
#set par(justify: true, leading: 0.6em, spacing: 0.9em)
#set heading(numbering: "1.1")
#show heading.where(level: 1): set text(size: 12pt)
#show heading.where(level: 2): set text(size: 10.5pt)
#set math.equation(numbering: "(1)")
#show figure.caption: set text(size: 8.5pt)
#show figure.where(kind: table): set figure.caption(position: top)
#show figure.caption: set align(left)
#show link: set text(fill: rgb("{BLUE}"))
#set table(inset: (x: 5pt, y: 3pt))

#align(center)[
  #text(size: 15pt, weight: "bold")[{esc(title)}]
  #v(0.4em)
  {AUTHOR} #h(0.6em)·#h(0.6em) #link("{REPO}")[github.com/Ath0ms38/exoplanet-chaser] #h(0.6em)·#h(0.6em) {datetime.now(UTC):%d %B %Y}
]

#block(inset: (x: 1.2cm))[#text(size: 9pt)[*Abstract.* We search the TESS data of the {sc["final"]} new Gaia DR4 transit candidates (Binnenfeld et al. 2026) and recover the transit of TIC {TIC} (Gaia DR4 {SID}, {esc(gaia_cid)}), which is not a TOI or CTOI and is not discussed by Binnenfeld et al. TESS shows {n_tr} transits of this G = {num(gmag, 1)}, {num(ap["teff_gspphot"], 0)} K dwarf, with P = {num(eph["P"], 7)} ± {num(eph["P_err"], 7)} d from Gaia and TESS combined. The transit fit gives R#sub[p] = {F("transit_fit", "Rp_rjup", 2)} R#sub[J], and the signal passes all light-curve and pixel-level vetting tests. The Gaia epoch photometry places the transit on the target, {num(dep["ratio_G_TESS"], 2)} ± {num(dep["ratio_err"], 2)} times deeper than in TESS. The mass is unconstrained.]]
"""
    )

    w(
        """= Data
*Gaia DR4* (ESA archive): `vari_planetary_transit` (period, epoch, depth, duration), `gaia_source`, `ap_xp` (GSP-Phot, FLAME), `all_source_rvs`, `gaia_exoplanet_candidates`, and the epoch photometry of the target (bulk-download files). Gaia times are barycentric TCB days from JD 2455197.5, converted with `astropy.time`: $t_"BJD,TDB" = "TDB"(2455197.5 + t_"Gaia")$.

*TESS* (MAST): SPOC, TESS-SPOC and QLP light curves, and TESScut pixel cut-outs (Brasseur et al. 2019). Gaia sources are matched to the TIC through their Gaia DR2 identifier, or by position after propagating the DR4 position to J2000."""
    )

    w(
        f"""= Candidate selection
{tfig(funnel_tab, "Selection of the candidate. $P_G$: Gaia period.", "funnel")}

== The sample
The list of new candidates is reconstructed from the tables of Binnenfeld et al. (2026). Of the {sc["transit"]} transit signals, {sc["known_in_table"]} are known planets or previously reported candidates and {sc["excluded"]} are rejected in the paper, which leaves {sc["final"]}. Gaia depths are converted from mmag with $delta_G = 1 - 10^(-0.4 Delta m slash 1000)$.

== TESS search at the Gaia period <triage>
For each star, all TESS light curves are stitched, each sector is detrended with a biweight filter (`wotan`, Hippke et al. 2019; window 0.5 d) and binned to 10 min, with noise $sigma = 1.4826 dot "median"(|f - "median"(f)|)$. Box least squares (`astropy`) runs within ±0.3 % of $P_G$, $P_G slash 2$ and $2 P_G$, for durations of 0.6, 1 and 1.5 times the Gaia duration $D$, with free phase. The best $"SNR" = delta slash sigma_delta$ is compared with the value the Gaia depth predicts,
$ "SNR"_"exp" = delta_G / sigma sqrt(N_"bin" D / P_G). $
A signal is classed as detected if SNR ≥ 10, absent if SNR < 7 while SNR#sub[exp] ≥ 20, and inconclusive otherwise. For detected signals, odd and even depths are compared and a secondary eclipse is searched for at all phases.

{len(seen)} stars show a signal. A signal at $2 P_G$ ({alias[2.0]} stars) indicates a binary with unequal eclipses folded together in Gaia, or a Gaia half-period alias; these are not pursued. Of the {alias[1.0]} at $P_G$, {len(seen1_oe)} show no odd/even difference and no secondary eclipse.

== Comparison with an independent analysis <sel>
An independent analysis of the same sample ({link_md(OTHER_REPO)}) examined {len(their_examined)} stars and retained {len(their_final)}, {len(their_kept)} of which are to be published; all {their7_seen} show a TESS signal in Sect. 2.2. Of the {len(seen1_oe)} stars, {n_mid["final"]} are retained there and {n_mid["alias"]} are assigned a period of $3 P_G$ or $P_G slash 3$; these are not considered further. The remaining {len(sel)} were examined there but not retained, and are vetted below.

TIC {TIC} is among them. That analysis requires more than five points per transit; within the Gaia duration of {num(vpt["duration_d"] * 24, 2)} h the {num(cov_in[0]["exp_s"] / 60, 0)}-min TESS data contain at most {math.ceil(vpt["duration_d"] * 86400 / cov_in[0]["exp_s"])} points, so the star was not processed.

== Vetting <tests>
*Detection.* Biweight detrending per sector (window $max(0.5 "d", 3 D)$, transits masked in a second pass). Box search within ±{num(100 * td["alias_window_frac"], 0)} % of $k P_G$, $k in {{1 slash 3, 1 slash 2, 1, 2, 3}}$, with $delta = tilde(f)_"out" - macron(f)_"in"$ and $sigma_delta = sigma_"out" slash sqrt(n_"in")$; a detection needs SNR ≥ {td["min_snr"]} over ≥ {td["min_transits"]} transits. An independent Transit Least Squares search (Hippke & Heller 2019) replaces the period if it finds a stronger unrelated one (SDE ≥ {num(td["full_min_sde"], 0)}).

*Odd/even.* $Delta_s = delta_"odd" - delta_"even"$ per sector, weighted mean with weights $sigma_s^(-2)$, error inflated by $sqrt(chi^2_"red")$; fail above {num(tv["odd_even_max_sigma"], 0)} σ.

*Secondary eclipse.* Box at phase 0.5 (fail above {num(tv["secondary_max_sigma"], 0)} σ) and a scan of all phases: $"median"("SNR"_k) sqrt(m) slash 1.2533 slash s$ over $m ≥ 3$ orbits, $s$ being the same statistic at 60 random phases; fail above {num(tv["secondary_scan_max_sigma"], 0)} (calibrated on known planets and false positives).

*Shape.* Trapezoid fit (`scipy`): fail if ingress + egress > {tv["vshape_max_ratio"]} T#sub[14]. LEO-Vetter flux tests (Kunimoto et al. 2025) with default thresholds.

*Pixels* (TESScut). Difference image $Delta I = I_"out" - I_"in"$ per transit (in: $|Delta t| < D slash 2$; out: $0.75 D < |Delta t| < 1.5 D$). Centroid test: flux-weighted centroid of $Delta I$ as a sky offset from the Gaia position; fail if > {num(tv["centroid_min_offset_arcsec"], 0)}″ and > {num(tv["centroid_max_sigma"], 0)} σ. PSF test: the stacked $Delta I$ is fitted with a Gaussian PSF on the target and, in turn, on every Gaia DR4 neighbour within {num(tg_["neighbour_radius_arcsec"], 0)}″ bright enough to cause the dip ($Delta G ≤ min({tv["psf_neighbour_max_dmag"]}, -2.5 log_10 delta + 0.5)$); fail if a neighbour fits better by $Delta chi^2 ≥ {num(tv["psf_dchi2_fail"], 0)}$, inconclusive if target and neighbour cannot be separated.

*Transit fit.* `batman` (Kreidberg 2015) sampled with `emcee` (Foreman-Mackey et al. 2013; {tc_["mcmc_walkers"]} walkers, {tc_["mcmc_steps"]} steps, {tc_["mcmc_burn"]} burn-in), quadratic limb darkening as $(q_1, q_2)$ (Kipping 2013), supersampled over the exposure. Free: $T_0, P, k = R_p slash R_star, b, log_10 rho_star, q_1, q_2$, uniform priors, Gaussian likelihood; medians with 16th–84th percentiles. Then
$ a / R_star = ((G rho_star P^2) / (3 pi))^(1 slash 3), quad T_14 = P / pi arcsin(sqrt((1+k)^2 - b^2) / (a slash R_star sin i)), quad T_"eq" = T_"eff" sqrt(R_star / (2a)) (1 - A)^(1 slash 4), $
with $A = {tc_["albedo"]}$ and $R_star$, $M_star$ from FLAME. Fail if $rho_star$ differs from $M_star slash R_star^3$ by > {num(tc_["density_max_sigma"], 0)} σ, or if the lower bound of $R_p$ exceeds {num(tc_["rp_max_rjup"], 0)} R#sub[J].

*Gaia radial velocities.* Excess scatter $s_"ex" = sqrt(s^2 - epsilon^2)$ from the robust scatter $s$ and mean error $epsilon$ of `all_source_rvs`. A companion of mass $M_2$ gives $K = (2 pi G slash P)^(1 slash 3) M_2 slash (M_1 + M_2)^(2 slash 3)$ and a scatter of about $K slash sqrt(2)$ at random phases.

{tfig(seven_tab, f"Vetting of the {len(sel)} remaining stars. SNR: search of Sect. 2.2. PSF: PSF test. RV s/ε: Gaia RV scatter over mean error.", "seven")}

A centroid offset or a secondary eclipse indicates an eclipsing binary on or near the target; "too large" means R#sub[p] > 2 R#sub[J]. Only {" and ".join(f"TIC {s['tic']}" for s in passing)} pass all tests. {" ".join(f"TIC {s['tic']} is discussed in Binnenfeld et al. (2026)." for s in in_paper)} {"" if target_named else f"TIC {TIC} is not."}"""
    )

    w(
        f"""= TIC {TIC} <target>
{tfig(params_tab, f"Parameters of TIC {TIC} ({esc(gaia_cid)}). Fitted values: medians with 16th–84th percentiles.", "params")}

== Star and TESS coverage
TIC {TIC} is a G = {num(gmag, 1)}, T#sub[eff] = {ap["teff_gspphot"]:.0f} K dwarf at {dist_pc:.0f} pc (@params). TESS observed it in sectors {", ".join(str(c["sector"]) for c in cov_in)} ({cov_in[0]["year"]}–{cov_in[-1]["year"]}) in {num(cov_in[0]["exp_s"] / 60, 0)}-min full-frame images; only {", ".join(authors)} light curves exist. In sectors {" and ".join(str(c["sector"]) for c in cov_out)} the star falls on CCD columns {" and ".join(f"{c['col']:.0f}" for c in cov_out)}, outside the science area (columns ≤ {SCIENCE_COL_MAX}).

== Detection and vetting
The box search recovers P = {F("guided_search", "period", 6)} d with SNR = {num(M("guided_search", "snr")[0], 1)} over {n_tr} transits; TLS without Gaia input finds P = {num(M("tls_search", "period")[0], 6)} d (SDE = {num(M("tls_search", "sde")[0], 1)}) (@fold). The fitted stellar density agrees with FLAME (@params). The signal passes all light-curve and pixel tests; TRICERATOPS gives FPP = {num(fpp.mean(), 3)} and NFPP = {num(nfpp.mean(), 4)}, {"below" if fpp_ok and nfpp_ok else "above"} the validation limits (@vettab).

{figure(fold_png, f"TESS QLP light curve of TIC {TIC} folded on the TESS period.", width="80%", label="fold")}

{tfig(vet_tab, vet_caption, "vettab")}

== Gaia epoch photometry
With the TESS shape ($k$, $a slash R_star$, $b$) fixed, each band $X$ is modelled as
$ F_X (t) = F_0 [1 - kappa_X (1 - m_X (t))], $
$m_X$ being the `batman` model with Claret limb darkening for band $X$ (VizieR VI/154 for Gaia, J/A+A/600/A30 for TESS). $F_0$ and $kappa_X$ come from linear least squares ($kappa_X = 1$: TESS depth), errors scaled by $sqrt(chi^2_"red")$. Period and epoch come from a joint χ² grid over all bands; a transit $n$ cycles away has uncertainty $sqrt(sigma_(T_0)^2 + n^2 sigma_P^2 + 2 n "cov"(P, T_0))$.

The transit is detected in G (Δχ² = {num(bands["G"]["dchi2_transit"], 0)}, {bands["G"]["n_in"]} in-transit epochs; @bandtab, @gaia). BP and RP are noisier and agree with each other ({num(dep["chroma_k_sigma"], 1)} σ). A secondary minimum of the ephemeris grid (Δχ² = {", ".join(num(x["dchi2"], 1) for x in eph["minima"] if x["dchi2"] > 0)}) is caused by {sum(cl["removed"]["G"].values())} G epochs with acquisition flag bit 4096 and disappears without them. Transits from {first_utc} to {last_utc} are predicted to ±{num(float(first["mid_sigma_min"]), 1)}–{num(float(last["mid_sigma_min"]), 1)} min.

{tfig(band_tab, band_caption, "bandtab")}

{figure("../gaia_epochs_TIC388560514.png", "Gaia DR4 epoch photometry (G, BP, RP) and TESS data folded on the joint ephemeris. k in the panel titles is $kappa$. Open circles: epochs with acquisition flag bit 4096.", width="88%", label="gaia", float_=True)}

== Gaia and TESS transit depths
After correction for limb darkening and the 30-min exposure, the G transit is {num(dep["ratio_G_TESS"], 2)} ± {num(dep["ratio_err"], 2)} times deeper than the TESS transit ({num(cl["depth"]["ratio_G_TESS"], 2)} ± {num(cl["depth"]["ratio_err"], 2)} without the flagged epochs). An additional TESS dilution of {pct(dep["extra_dilution"], 0)} ± {pct(dep["extra_dilution_err"], 0)} would account for the difference and give R#sub[p] = {num(dep["Rp_rjup_corrected"], 2)} ± {num(dep["Rp_rjup_corrected_err"], 2)} R#sub[J].

Gaia DR4 sources within 21″ contribute {pct(nb["ratio_1px"], 0)} of the target's G flux, mainly {nb_txt}. QLP does not measure this contamination (Huang et al. 2020). The QLP depth increases with aperture size, and a PSF model of the pixels gives {pct(min(tvals))}–{pct(max(tvals))} depending on the PSF width (@depthfig). The discrepancy remains unresolved.

{figure("depth_comparison.png", depth_caption, width="88%", label="depthfig")}

== Gaia radial velocities
The {int(float(rvt["n_epochs"]))} RVS epochs have a robust scatter of {num(float(rvt["rv_std_robust"]), 1)} km s#super[−1] for a mean error of {num(rv_err, 1)} km s#super[−1]. Attributed to the companion, the excess would imply about {num(m2_of(math.sqrt(2) * float(rvt["excess_rms"]), float(rvt["m1"]), float(rvt["period"])) * MJ_PER_MSUN, 0)} M#sub[J]. However, {cal["n_above"]} of {cal["n"]} confirmed planet hosts of Binnenfeld et al. with similar errors (±25 %) show a ratio at least as large, so the test does not discriminate between planetary and stellar companions at this magnitude.

== Catalogue cross-checks
Apart from the Gaia DR4 transit classification, no catalogue in @cattab reports a signal on the target.{(" ATLAS lists the " + f"{float(atlas[0]['_r']):.1f}″" + " neighbour as a variable of class " + chr(34) + esc(atlas[0].get("Class", "")) + chr(34) + ".") if atlas else ""} The TIC gives no TESS priority (the star is not in the Candidate Target List) and no contamination ratio. At T = {num(float(ticrec["Tmag"]), 2)} the star lies within the QLP faint-star search of sectors 1–26 (T < 13.5; Kunimoto et al. 2022), which did not report it.

{tfig(cat_tab, f"Catalogues searched for TIC {TIC}.", "cattab")}"""
    )

    w(
        f"""= Results
- Gaia and TESS see the same transit: P = {num(eph["P"], 7)} ± {num(eph["P_err"], 7)} d, T#sub[14] = {F("transit_fit", "t14", 2)} h.
- The transit is flat-bottomed, with no odd/even difference and no secondary eclipse; the stellar density agrees with FLAME.
- The TESS signal is centred on the target, and Gaia detects the transit on the target with consistent BP and RP depths.
- R#sub[p] = {F("transit_fit", "Rp_rjup", 2)} R#sub[J] (TESS) or {num(dep["Rp_rjup_corrected"], 2)} ± {num(dep["Rp_rjup_corrected_err"], 2)} R#sub[J] (Gaia depth), T#sub[eq] ≈ {num(teq[0], 0)} K.
- Unresolved: the mass (a brown dwarf or low-mass star of similar radius is not excluded), the Gaia/TESS depth difference, contamination in a crowded field, and NFPP above the validation limit. No follow-up observations exist.

#heading(numbering: none)[Software]
{", ".join(f"{esc(p)} {esc(v)}" for p, v in versions())}.

#heading(numbering: none)[References]
#text(size: 8.5pt)[
- Binnenfeld A. et al. 2026, A&A, doi:10.1051/0004-6361/202662746, arXiv:2612.03385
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

"""
    )

    src = "\n\n".join(D)
    (OUT / "paper.typ").write_text(src)
    import typst

    typst.compile(str(OUT / "paper.typ"), output=str(OUT / "paper.pdf"), root=str(REPORTS))
    print(f"written: {(OUT / 'paper.pdf').relative_to(ROOT)}")

    # ------------------------------------------------------------ summary (same numbers)
    full_url = f"{REPO}/blob/main/reports/paper_TIC388560514/paper.pdf"
    # the summary's catalogue sentence is checked against the data
    assert n_toi == n_ctoi == 0 and nov_d["simbad"] == "no_match"
    assert len(veb) == 0 and len(nss) == 0
    assert all(not v for k, v in vz_target.items() if k != "J/MNRAS/522/29")
    assert all(float(r["Score"]) == 0.0 for r in green)
    S: list[str] = [D[0].split("#align(center)")[0]]
    s_ = S.append
    s_(
        f"""#align(center)[
  #text(size: 15pt, weight: "bold")[{esc(title)}]
  #v(0.4em)
  {AUTHOR} #h(0.6em)·#h(0.6em) {datetime.now(UTC):%d %B %Y} #h(0.6em)·#h(0.6em) Full report: #link("{full_url}")[github.com/Ath0ms38/exoplanet-chaser]
]

#block(inset: (x: 1.2cm))[#text(size: 9pt)[*Abstract.* {D[0].split("*Abstract.* ")[1].split("]]")[0]}]]

= Data and selection
We use the Gaia DR4 transit table (`vari_planetary_transit`), astrophysical parameters (GSP-Phot, FLAME), epoch photometry and RVS epochs, and the TESS light curves (SPOC, TESS-SPOC, QLP) and TESScut pixel data available at MAST. The selection, starting from the {sc["final"]} new candidates of Binnenfeld et al. (2026), is summarised in @funnel.

{tfig(funnel_tab, "Selection of the candidate. $P_G$: Gaia period.", "funnel")}

TESS light curves are detrended with a biweight filter (`wotan`) and searched with box least squares at $P_G$, $P_G slash 2$ and $2 P_G$; a signal is retained if SNR ≥ 10. An independent analysis of the same sample ({link_md(OTHER_REPO)}) retained {len(their_final)} stars; the {len(sel)} it examined but did not retain were vetted in full (@seven). TIC {TIC} was not processed there: that analysis requires more than five points per transit, and within the Gaia duration of {num(vpt["duration_d"] * 24, 2)} h the {num(cov_in[0]["exp_s"] / 60, 0)}-min TESS data contain at most {math.ceil(vpt["duration_d"] * 86400 / cov_in[0]["exp_s"])} points.

{tfig(seven_tab, f"Vetting of the {len(sel)} remaining stars. SNR: TESS search at the Gaia period. PSF: PSF localisation. RV s/ε: Gaia RV scatter over mean error.", "seven")}

Only {" and ".join(f"TIC {s['tic']}" for s in passing)} pass all tests. {" ".join(f"TIC {s['tic']} is discussed in Binnenfeld et al. (2026)." for s in in_paper)} {"" if target_named else f"TIC {TIC} is not."}

= TIC {TIC}
{tfig(params_tab, f"Parameters of TIC {TIC} ({esc(gaia_cid)}). Fitted values: medians with 16th–84th percentiles.", "params")}

== TESS detection and vetting
TESS observed the star in sectors {", ".join(str(c["sector"]) for c in cov_in)} ({cov_in[0]["year"]}–{cov_in[-1]["year"]}) in {num(cov_in[0]["exp_s"] / 60, 0)}-min full-frame images; only {", ".join(authors)} light curves exist, and the star is off the science area in sectors {" and ".join(str(c["sector"]) for c in cov_out)}. The box search recovers P = {F("guided_search", "period", 6)} d with SNR = {num(M("guided_search", "snr")[0], 1)} over {n_tr} transits, and TLS without Gaia input finds the same period (SDE = {num(M("tls_search", "sde")[0], 1)}; @fold). The transit is fitted with `batman` and `emcee` (@params). It passes all light-curve and pixel tests; TRICERATOPS gives FPP = {num(fpp.mean(), 3)} and NFPP = {num(nfpp.mean(), 4)}, {"below" if fpp_ok and nfpp_ok else "above"} the validation limits (@vettab).

{figure(fold_png, f"TESS QLP light curve of TIC {TIC} folded on the TESS period.", width="72%", label="fold")}

{tfig(vet_tab, "Vetting of TIC " + str(TIC) + ". Methods and TRICERATOPS settings are given in the full report.", "vettab")}

== Gaia epoch photometry
With the TESS transit shape fixed and band-specific limb darkening, the depth in each Gaia band is fitted as a multiple $kappa$ of the TESS depth. The transit is detected in G on the target itself (Δχ² = {num(bands["G"]["dchi2_transit"], 0)}, {bands["G"]["n_in"]} in-transit epochs, $kappa_G$ = {num(bands["G"]["k"], 2)} ± {num(bands["G"]["k_err"], 2)}); BP and RP are noisier and agree with each other (@gaia). A joint fit of Gaia and TESS gives P = {num(eph["P"], 7)} ± {num(eph["P_err"], 7)} d; transits from {first_utc} to {last_utc} are predicted to ±{num(float(first["mid_sigma_min"]), 1)}–{num(float(last["mid_sigma_min"]), 1)} min.

{figure("../gaia_epochs_TIC388560514.png", "Gaia DR4 epoch photometry (G, BP, RP) and TESS data folded on the joint ephemeris. k in the panel titles is $kappa$. Open circles: epochs with acquisition flag bit 4096.", width="80%", label="gaia", float_=True)}

== Transit depth, radial velocities and catalogues
The G transit is {num(dep["ratio_G_TESS"], 2)} ± {num(dep["ratio_err"], 2)} times deeper than the TESS transit. Gaia DR4 sources within 21″ contribute {pct(nb["ratio_1px"], 0)} of the target's G flux and QLP does not measure this contamination; an additional TESS dilution of {pct(dep["extra_dilution"], 0)} ± {pct(dep["extra_dilution_err"], 0)} would give R#sub[p] = {num(dep["Rp_rjup_corrected"], 2)} ± {num(dep["Rp_rjup_corrected_err"], 2)} R#sub[J]. A pixel-level PSF model does not settle the difference.

The Gaia RVS scatter ({num(rv_ratio, 1)} times the mean error over {int(float(rvt["n_epochs"]))} epochs) is matched or exceeded by {cal["n_above"]} of {cal["n"]} confirmed planet hosts with similar errors, so it does not constrain the mass.

The star is not a TOI or CTOI, has no SIMBAD entry, no Gaia DR4 eclipsing-binary or non-single-star solution, and is not flagged in the TESS eclipsing-binary, ZTF, ASAS-SN, ATLAS or Gaia DR3 variability catalogues searched. It is not in the TESS Candidate Target List; at T = {num(float(ticrec["Tmag"]), 2)} it lies within the QLP faint-star search of sectors 1–26 (Kunimoto et al. 2022), which did not report it.

= Results
- Gaia and TESS see the same transit: P = {num(eph["P"], 7)} ± {num(eph["P_err"], 7)} d, T#sub[14] = {F("transit_fit", "t14", 2)} h.
- The transit is flat-bottomed, with no odd/even difference and no secondary eclipse; the stellar density agrees with FLAME.
- The TESS signal is centred on the target, and Gaia detects the transit on the target with consistent BP and RP depths.
- R#sub[p] = {F("transit_fit", "Rp_rjup", 2)} R#sub[J] (TESS) or {num(dep["Rp_rjup_corrected"], 2)} ± {num(dep["Rp_rjup_corrected_err"], 2)} R#sub[J] (Gaia depth), T#sub[eq] ≈ {num(teq[0], 0)} K.
- Unresolved: the mass (a brown dwarf or low-mass star of similar radius is not excluded), the Gaia/TESS depth difference, contamination in a crowded field, and NFPP above the validation limit. No follow-up observations exist.

#heading(numbering: none)[References]
#text(size: 8.5pt)[
- Binnenfeld A. et al. 2026, A&A, doi:10.1051/0004-6361/202662746, arXiv:2612.03385
- Giacalone S. et al. 2021, AJ 161, 24
- Hippke M. & Heller R. 2019, A&A 623, A39; Hippke M. et al. 2019, AJ 158, 143
- Huang C. X. et al. 2020, RNAAS 4, 204
- Kunimoto M. et al. 2022, ApJS 259, 33
- Kunimoto M. et al. 2025, AJ 170, 280
]
"""
    )
    (OUT / "summary.typ").write_text("\n\n".join(S))
    typst.compile(str(OUT / "summary.typ"), output=str(OUT / "summary.pdf"), root=str(REPORTS))
    print(f"written: {(OUT / 'summary.pdf').relative_to(ROOT)}")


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
