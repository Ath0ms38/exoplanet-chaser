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
from common import adql  # noqa: E402
from compare_community import REFERENCE, read_reference, selected_for_full_vetting  # noqa: E402
from rv_scatter_check import MJ_PER_MSUN, m2_of  # noqa: E402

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


def figure(path: str, caption: str, width: str = "100%", label: str = "") -> str:
    lab = f" <{label}>" if label else ""
    return f'#figure(image("{path}", width: {width}), caption: [{caption}]){lab}'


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
    in_paper = [s for s in passing if s["in_paper"] and s["tic"] != TIC]
    triage_tab = table(
        ["Triage result", "Stars"],
        [
            [esc("light curve could not be read" if k.startswith("TESS: error") else k), str(v)]
            for k, v in status.most_common()
        ],
    )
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
#set figure(placement: auto)

#align(center)[
  #text(size: 15pt, weight: "bold")[{esc(title)}]
  #v(0.4em)
  Ath0ms38 #h(0.6em)·#h(0.6em) #link("{REPO}")[github.com/Ath0ms38/exoplanet-chaser] #h(0.6em)·#h(0.6em) {datetime.now(UTC):%d %B %Y}
]

#block(inset: (x: 1.2cm))[#text(size: 9pt)[*Abstract.* We searched TESS light curves for the {sc["final"]} new transit candidates of Gaia DR4 (Binnenfeld et al. 2026). {len(seen)} show a TESS signal at the Gaia period, half of it or twice it. Most of the convincing ones were found first by an independent analysis that is preparing to publish them. That analysis missed TIC {TIC} (Gaia DR4 {SID}, {esc(gaia_cid)}) because of a software error. TESS shows {n_tr} transits of this G = {num(gmag, 1)} star, a {num(ap["teff_gspphot"], 0)} K dwarf at {dist_pc:.0f} pc. The joint Gaia and TESS ephemeris gives P = {num(eph["P"], 7)} ± {num(eph["P_err"], 7)} d. A transit fit gives R#sub[p] = {F("transit_fit", "Rp_rjup", 2)} R#sub[J] and a stellar density that matches Gaia FLAME. The signal passes the odd/even, secondary-eclipse, shape, centroid and PSF-localisation tests. TRICERATOPS gives FPP = {num(fpp.mean(), 3)} and NFPP = {num(nfpp.mean(), 4)}. The transit is also visible in the Gaia epoch photometry of the star, with consistent depths in BP and RP. The Gaia transit is {num(dep["ratio_G_TESS"], 2)} ± {num(dep["ratio_err"], 2)} times deeper than the TESS one, which we cannot yet explain. The companion's mass is not measured.]]
"""
    )

    w(
        f"""= Introduction
Gaia DR4 lists {sc["transit"]} transit signals found in the sparse Gaia photometry (table `vari_planetary_transit`). Binnenfeld et al. (2026) classify {sc["final"]} of them as new candidates. They compare the sample with TESS as a whole but do not list or localise individual sources. {"Our target is mentioned in their paper." if target_named else "Our target is not mentioned in their paper."}

We searched TESS for all {sc["final"]} candidates. An independent public analysis of the same sample ({link_md(OTHER_REPO)}) reached the strongest candidates before us and is preparing a paper on seven of them, so we leave those aside. One star dropped out of that analysis because of a software error. This note presents that star, TIC {TIC}, and the selection that led to it."""
    )

    w(
        f"""= Data and sample
Gaia DR4 data come from the ESA archive: `vari_planetary_transit`, `gaia_source`, `ap_xp` (GSP-Phot and FLAME), `all_source_rvs` and `gaia_exoplanet_candidates`. The epoch photometry of the target was read from the bulk-download files, because the DataLink service was down. Gaia times are barycentric TCB days from JD 2455197.5. We convert them with `astropy.time` as $t_"BJD,TDB" = "TDB"(2455197.5 + t_"Gaia")$. TESS light curves (SPOC, TESS-SPOC, QLP) come from MAST, and pixel cut-outs from TESScut (Brasseur et al. 2019). Gaia sources are matched to the TIC through their Gaia DR2 identifier. If that fails, we match by position after propagating the DR4 position to J2000.

The list of new candidates is not a column of the archive, so we rebuilt it from the paper's tables. Of the {sc["transit"]} sources, {sc["known_in_table"]} are known planets or previously reported candidates, which leaves {sc["new"]}. Removing the {sc["excluded"]} sources the paper rejects leaves {sc["final"]}, as in the paper. Gaia depths in mmag are converted with $delta_G = 1 - 10^(-0.4 Delta m slash 1000)$."""
    )

    w(
        f"""= Search of the {sc["final"]} candidates in TESS <triage>
For each star we stitch all TESS light curves, detrend each sector with a biweight filter (`wotan`, Hippke et al. 2019; window 0.5 d) and bin the data to 10 min. The noise is
$ sigma = 1.4826 dot "median"(|f - "median"(f)|). $
We run box least squares (`astropy`) within ±0.3 % of $P_G$, $P_G slash 2$ and $2 P_G$, for durations of 0.6, 1 and 1.5 times the Gaia duration $D$. The Gaia epoch, extrapolated by several years, does not constrain the TESS phase, so the phase is left free. The best $"SNR" = delta slash sigma_delta$ is compared with the value expected from the Gaia depth,
$ "SNR"_"exp" = delta_G / sigma sqrt(N_"bin" D / P_G). $
A star counts as seen if SNR ≥ 10. It counts as absent if SNR < 7 while SNR#sub[exp] ≥ 20. All other cases are inconclusive.

{triage_tab}

Of the {len(seen)} stars seen by TESS, {alias[1.0]} peak at $P_G$, {alias[2.0]} at $2 P_G$ (mostly eclipsing binaries whose two eclipses Gaia folded together) and {alias[0.5]} at $P_G slash 2$. Systematics at the edges of TESS sectors sometimes mimic a single transit, so this step only serves as triage."""
    )

    w(
        f"""= Selection <sel>
The other analysis ({len(their_examined)} stars examined, {len(their_final)} in its final table, {len(their_kept)} in its paper) and ours agree on the strongest candidates: we see all {their7_seen} of its paper candidates at the Gaia period. To find stars it may have set aside, we kept those that (i) we see at exactly $P_G$ ({len(seen1)}), (ii) pass our odd/even and secondary-eclipse checks ({len(seen1_oe)}), and (iii) it also finds at $P_G$, but leaves out of its final table. This leaves {len(sel)} stars. The rule is in `studies/gaia_transits/compare_community.py`, and the membership of the other analysis's tables is saved in `{REFERENCE.relative_to(ROOT)}`.

For TIC {TIC}, the other code stopped with an error ("attempt to get argmax of an empty sequence"). It keeps a transit only if it holds more than 5 points, but 30-min data hold at most 4 or 5 points within the transit, so no transit was kept. Its paper says one star "could not be processed". We reported the error on GitHub (issue \\#1)."""
    )

    w(
        f"""= Vetting <tests>
The {len(sel)} stars go through our pipeline (`src/exohunter/`). The thresholds are listed in Appendix A.

*Detection.* Each sector is detrended with a biweight filter of window $max(0.5 "d", 3 D)$, masking the transits in a second pass. A guided box search covers ±{num(100 * td["alias_window_frac"], 0)} % around $k P_G$, $k in {{1 slash 3, 1 slash 2, 1, 2, 3}}$, with depth $delta = tilde(f)_"out" - macron(f)_"in"$ and error $sigma_"out" slash sqrt(n_"in")$. A detection needs SNR ≥ {td["min_snr"]} over at least {td["min_transits"]} transits. A blind Transit Least Squares search (Hippke & Heller 2019) runs independently. If it finds a stronger, unrelated period (SDE ≥ {num(td["full_min_sde"], 0)}), that period replaces the Gaia one.

*Odd/even.* The odd and even depths are compared within each sector, $Delta_s = delta_"odd" - delta_"even"$, then averaged with weights $sigma_s^(-2)$. The error is inflated by $sqrt(chi^2_"red")$ when the sectors disagree. The test fails above {num(tv["odd_even_max_sigma"], 0)} σ.

*Secondary eclipse.* We fit a box at phase 0.5 (fail above {num(tv["secondary_max_sigma"], 0)} σ) and scan all phases for eccentric orbits. At the best phases of the scan, the SNR is measured orbit by orbit. The statistic is $"median"("SNR"_k) sqrt(m) slash 1.2533 slash s$, with $m ≥ 3$ orbits and $s$ the same statistic at 60 random phases. The limit of {num(tv["secondary_scan_max_sigma"], 0)} was calibrated on TESS light curves of known planets and false positives.

*Shape.* A trapezoid fit (`scipy`) fails if ingress plus egress exceeds {tv["vshape_max_ratio"]} T#sub[14]. We also run the flux-based tests of LEO-Vetter (Kunimoto et al. 2025) with their default thresholds.

*Pixels.* For each transit we form the difference image $Delta I = I_"out" - I_"in"$ from TESScut data. The in-transit window is $|Delta t| < D slash 2$ and the out-of-transit window $0.75 D < |Delta t| < 1.5 D$. The flux-weighted centroid of $Delta I$ is converted to a sky offset from the Gaia position. The test fails if the mean offset exceeds {num(tv["centroid_min_offset_arcsec"], 0)}″ and {num(tv["centroid_max_sigma"], 0)} σ. In a second test, we fit the stacked difference image with a Gaussian PSF placed in turn on the target and on every Gaia DR4 neighbour within {num(tg_["neighbour_radius_arcsec"], 0)}″ that could produce the dip ($Delta G ≤ min({tv["psf_neighbour_max_dmag"]}, -2.5 log_10 delta + 0.5)$). It fails if a neighbour fits better by $Delta chi^2 ≥ {num(tv["psf_dchi2_fail"], 0)}$, and is inconclusive if the target and a neighbour cannot be told apart.

*False-positive probability.* TRICERATOPS (Giacalone et al. 2021) gives $"FPP" = 1 - (P_"TP" + P_"PTP" + P_"DTP")$ and $"NFPP" = P_"NTP" + P_"NEB" + P_"NEBx2P"$; a candidate is validated if FPP < {tv["triceratops_fpp_max"]} and NFPP < {tv["triceratops_nfpp_max"]}. Its neighbour list comes from the TIC, so we add the missing Gaia DR4 stars at their own positions. Their TESS magnitudes come from $T = G - 0.00522555 C^3 + 0.0891337 C^2 - 0.633923 C + 0.0324473$, $C = G_"BP" - G_"RP"$ (Stassun et al. 2019). The model is integrated over the 30-min exposure.

*Transit fit.* We sample a `batman` model (Kreidberg 2015) with `emcee` (Foreman-Mackey et al. 2013; {tc_["mcmc_walkers"]} walkers, {tc_["mcmc_steps"]} steps, {tc_["mcmc_burn"]} burn-in). The model has quadratic limb darkening sampled as $(q_1, q_2)$ (Kipping 2013) and is supersampled over the exposure. The free parameters are $T_0, P, k = R_p slash R_star, b, log_10 rho_star, q_1, q_2$, with uniform priors ($|P slash P_"in" - 1| < 0.01$, $0 < k < 1$, $0 ≤ b < 1 + k$, $-3 < log_10 rho_star < 2$), and the likelihood is Gaussian. Values are medians with 16th–84th percentiles. Derived quantities:
$ a / R_star = ((G rho_star P^2) / (3 pi))^(1 slash 3), quad T_14 = P / pi arcsin(sqrt((1+k)^2 - b^2) / (a slash R_star sin i)), quad T_"eq" = T_"eff" sqrt(R_star / (2a)) (1 - A)^(1 slash 4), $
with $A = {tc_["albedo"]}$. $R_star$ and $M_star$ come from FLAME. The fit fails if $rho_star$ differs from $M_star slash R_star^3$ by more than {num(tc_["density_max_sigma"], 0)} σ, or if the lower bound of $R_p$ exceeds {num(tc_["rp_max_rjup"], 0)} R#sub[J].

*Radial velocities.* From the `all_source_rvs` summary (robust scatter $s$, mean error $epsilon$), the excess scatter is $s_"ex" = sqrt(s^2 - epsilon^2)$. A companion of mass $M_2$ would give $K = (2 pi G slash P)^(1 slash 3) M_2 slash (M_1 + M_2)^(2 slash 3)$, and epochs taken at random phases scatter by about $K slash sqrt(2)$."""
    )

    w(
        f"""= Results for the {len(sel)} stars
{seven_tab}
SNR: TESS triage. PSF: localisation test. RV s/ε: scatter of the Gaia epoch velocities over their mean error.

Only {", ".join(f"TIC {s['tic']}" for s in passing)} pass every test. {" ".join(f"TIC {s['tic']} is one of the examples shown by Binnenfeld et al. (2026)." for s in in_paper)} We study TIC {TIC} below."""
    )

    w(
        f"""= TIC {TIC} = {esc(gaia_cid)}
== Star and detections
{star_tab}

Gaia reports P = {num(vpt["period"], 6)} d, a {num(vpt["duration_d"] * 24, 2)} h duration and a {num(vpt["depth_mmag"], 1)} mmag ({pct(vpt["depth_frac"])}) depth, from {num_in} in-transit measurements in G, BP and RP combined. TESS observed the star only in full-frame images (QLP, sectors {", ".join(str(s["sector"]) for s in sh)}, 30-min cadence). The guided search finds P = {F("guided_search", "period", 6)} d with SNR = {num(M("guided_search", "snr")[0], 1)} over {n_tr} transits. The blind TLS search, which has no Gaia input, finds P = {num(M("tls_search", "period")[0], 6)} d with SDE = {num(M("tls_search", "sde")[0], 1)}.

{figure(fold_png, f"TESS QLP light curve of TIC {TIC}, folded on the TESS period.", label="fold")}

== Transit fit and vetting
#grid(columns: (1fr, 1.3fr), gutter: 12pt, [{fit_tab}], [{vet_tab}])

The stellar density from the transit, {pm(*rho_fit, 2)} g cm#super[−3], agrees with the FLAME value of {num(rho_cat[0], 2)} g cm#super[−3]. Five TRICERATOPS runs give FPP = {num(fpp.mean(), 3)} ± {num(fpp.std(ddof=1), 3)} and NFPP = {num(nfpp.mean(), 4)} ± {num(nfpp.std(ddof=1), 4)}. The most probable scenarios are {scen_txt}. With NFPP above {tv["triceratops_nfpp_max"]}, the candidate is not statistically validated by the criteria of Giacalone et al. (2021). TRICERATOPS only uses the TESS pixels and cannot account for the Gaia detection on the star itself.

== Gaia epoch photometry
We fix the transit shape ($k$, $a slash R_star$, $b$) to the TESS fit and model each band $X$ as
$ F_X (t) = F_0 [1 - kappa_X (1 - m_X (t))], $
where $m_X$ is the `batman` model with Claret limb-darkening coefficients for band $X$ (VizieR VI/154 for Gaia, J/A+A/600/A30 for TESS). We fit $F_0$ and $kappa_X$ by linear least squares, so $kappa_X = 1$ means the TESS depth. Errors are scaled by $sqrt(chi^2_"red")$. Period and epoch come from a joint χ² grid over all bands, and the uncertainty of a transit $n$ cycles away is $sqrt(sigma_(T_0)^2 + n^2 sigma_P^2 + 2 n "cov"(P, T_0))$.

{band_tab}

The transit is clear in G and weaker in BP and RP, whose depths agree with each other ({num(dep["chroma_k_sigma"], 1)} σ). The joint ephemeris is P = {num(eph["P"], 7)} ± {num(eph["P_err"], 7)} d and T#sub[0] = {num(eph["T0"], 5)} ± {num(eph["T0_err"], 5)} BJD#sub[TDB]. A second minimum of the period grid (Δχ² = {", ".join(num(x["dchi2"], 1) for x in eph["minima"] if x["dchi2"] > 0)}) comes from {sum(cl["removed"]["G"].values())} G epochs flagged with acquisition bit 4096; without them it disappears. Transits between {first_utc} and {last_utc} are predicted to ±{num(float(first["mid_sigma_min"]), 1)}–{num(float(last["mid_sigma_min"]), 1)} min.

{figure("../gaia_epochs_TIC388560514.png", "Gaia DR4 epoch photometry (G, BP, RP) and TESS data folded on the joint ephemeris. The depth scale k in the panel titles is $kappa$. Open circles mark epochs with acquisition flag bit 4096.", label="gaia")}

== Gaia and TESS depths
After limb darkening and the 30-min smearing, the G transit is {num(dep["ratio_G_TESS"], 2)} ± {num(dep["ratio_err"], 2)} times deeper than the TESS one ({num(cl["depth"]["ratio_G_TESS"], 2)} ± {num(cl["depth"]["ratio_err"], 2)} without the flagged epochs). If the TESS light curve were diluted by {pct(dep["extra_dilution"], 0)} ± {pct(dep["extra_dilution_err"], 0)} more than corrected for, the radius would be {num(dep["Rp_rjup_corrected"], 2)} ± {num(dep["Rp_rjup_corrected_err"], 2)} R#sub[J].

The field is crowded: Gaia DR4 stars within 21″ add {pct(nb["ratio_1px"], 0)} of the target's G flux, mostly {nb_txt}. QLP does not measure contamination: it scales each light curve to the target's TIC magnitude, and light outside the aperture can reduce the measured depth (Huang et al. 2020). Measured the same way in each QLP flux, the central depth is: {qlp_txt}. The detrended flux also rises slightly just outside the transit ({qlp_shoulder}), so the detrending may absorb part of the dip.

To measure the depth directly, we modelled the TESScut images with a Gaussian PSF for every Gaia DR4 star down to ΔT = 7 ({n_mod} stars per sector; `pixel_depth.py`). On HAT-P-25, an uncrowded known planet, this gives {pct(min(hv))}–{pct(max(hv))} against {pct(pdc[0])} for the SPOC light curve. For TIC {TIC}, neighbours within 2.5 pixels hold {num(sh[0]["neighbour_flux_ratio_within_2p5px"], 1)} times its flux, and the result ranges from {pct(min(tvals))} to {pct(max(tvals))} depending on the PSF width (@depthfig). {n_deeper} of the {len(tvals)} variants are deeper than QLP, but the spread is as large as the gap. The difference therefore remains unexplained. The Gaia depth, based on {bands["G"]["n_in"]} in-transit epochs, could also be biased high.

{figure("depth_comparison.png", depth_caption, width="88%", label="depthfig")}

== Radial velocities
Gaia DR4 gives {int(float(rvt["n_epochs"]))} epoch velocities with a robust scatter of {num(float(rvt["rv_std_robust"]), 1)} km s#super[−1] and a mean error of {num(rv_err, 1)} km s#super[−1]. Taken alone, this excess would point to a companion of about {num(m2_of(math.sqrt(2) * float(rvt["excess_rms"]), float(rvt["m1"]), float(rvt["period"])) * MJ_PER_MSUN, 0)} M#sub[J]. However, {cal["n_above"]} of {cal["n"]} confirmed planet hosts from Binnenfeld et al. with similar errors (±25 %) show a ratio at least as large. At this brightness the test does not separate planets from stellar companions.

== Previous identifications
The star is not in {", ".join(esc(x) for x in not_found)}{("; " + esc("; ".join(other))) if other else ""}. A wider search (SIMBAD within 60″, VizieR within 10″, the Gaia DR4 eclipsing-binary, variability and non-single-star tables, and the ExoFOP target page) found nothing either."""
    )

    w(
        f"""= Conclusion
TIC {TIC} shows the same transit in Gaia and TESS: same period, consistent epochs, a flat-bottomed shape, no odd/even difference or secondary eclipse, a stellar density that matches FLAME, a signal centred on the target in the TESS pixels, and consistent depths in BP and RP. Its radius, {F("transit_fit", "Rp_rjup", 2)} R#sub[J] from TESS or {num(dep["Rp_rjup_corrected"], 2)} ± {num(dep["Rp_rjup_corrected_err"], 2)} R#sub[J] from the Gaia depth, fits a giant planet on a {num(eph["P"], 2)}-d orbit with T#sub[eq] ≈ {num(teq[0], 0)} K.

It remains a candidate. Its mass is unknown, so a brown dwarf or a low-mass star cannot be excluded. TRICERATOPS does not validate it, the TESS field is crowded, and the Gaia and TESS depths disagree. No follow-up observations exist. The candidate has not been submitted to ExoFOP.

#heading(numbering: none)[Software and data]
Gaia (ESA/DPAC), TESS (MAST, QLP), TIC, ExoFOP, exoplanet.eu, SIMBAD and VizieR. Packages: {", ".join(f"{esc(p)} {esc(v)}" for p, v in versions())}. Every number in this note is produced by `studies/gaia_transits/paper_TIC388560514.py` from the pipeline database and data files. Code version: {esc(git_version())}.

#heading(numbering: none)[References]
#text(size: 8.5pt)[
- Binnenfeld A. et al. 2026, A&A, arXiv:2612.03385
- Brasseur C. E. et al. 2019, ASCL:1905.007 (Astrocut)
- Claret A. 2017, A&A 600, A30; Claret A. 2019, VizieR VI/154
- Foreman-Mackey D. et al. 2013, PASP 125, 306
- Giacalone S. et al. 2021, AJ 161, 24
- Hippke M. & Heller R. 2019, A&A 623, A39; Hippke M. et al. 2019, AJ 158, 143
- Huang C. X. et al. 2020, RNAAS 4, 204
- Kipping D. 2013, MNRAS 435, 2152
- Kreidberg L. 2015, PASP 127, 1161
- Kunimoto M. et al. 2025, AJ 170, 280
- Stassun K. G. et al. 2019, AJ 158, 138
]

#v(1em)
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


def link_md(url: str) -> str:
    return f'#link("{url}")[{esc(url.removeprefix("https://"))}]'


if __name__ == "__main__":
    main()
