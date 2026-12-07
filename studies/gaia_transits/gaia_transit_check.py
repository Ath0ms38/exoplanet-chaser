"""Transit of TIC 388560514 (Gaia DR4 2008099972007162368) in the Gaia epoch photometry,
joint Gaia + TESS ephemeris and Gaia/TESS depth mismatch.

Inputs (all cached after the first run):
- Gaia DR4 epoch photometry (bulk repository, `gaia_epochs_bulk.py`);
- TESS fit (batman + emcee) of EH-000387 in `metrics_latest` (database opened read-only);
- QLP light curves of sectors 16, 17 and 24 (MAST cache);
- Claret quadratic limb darkening (VizieR, mirror of `novelty.vizier_server`):
  VI/154 (Gaia bands, ATLAS models) and J/A+A/600/A30 (TESS, ATLAS models);
- GSP-Phot / FLAME (cache `gaia/ap_xp`), 210″ Gaia DR4 cone (cache `gaia/gaia_cone_triceratops`).

Outputs (in English: the folder is meant for the Gaia team):
- reports/gaia_epochs_TIC388560514.md, .png, .json;
- reports/gaia_epochs_TIC388560514_ephemeris.csv.

Method: the transit shape (rp, a/R*, b) is that of the TESS fit; for each data set
(G, BP, RP, TESS) the flux is modelled as F0 × [1 − k × (1 − m_X(t))], where m_X is the
batman model with the limb darkening of band X, and (F0, k) are fitted linearly
(k ≥ 0). k = 1 means "same depth as expected from the TESS fit". The period and
epoch are scanned on a grid (±20 σ TESS); the errors of each data set are inflated by
√(reduced χ²) at the best fit.
"""

from __future__ import annotations

import io
import json
import math
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import duckdb
import matplotlib
import numpy as np
from astropy.io import fits
from astropy.table import Table

matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "transit_astrometry"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CTX
from gaia_epochs_bulk import epochs

from exohunter.detect import lightcurve as lcmod
from exohunter.ingest.tess import LightCurve
from exohunter.timescales import btjd_to_bjd_tdb, gaia_to_bjd_tdb

SOURCE_ID = 2008099972007162368
TIC = 388560514
CAND = "EH-000387"
REGION_HINT = "31323/sector_001"
SECTORS = (16, 17, 24)
DB_COPY = Path("/tmp/claude-1000/s/893055733220/scratchpad/dossier/dbcopy2/exohunter.duckdb")
OUT = CTX.root / "reports"
STEM = "gaia_epochs_TIC388560514"
PRED_START, PRED_END = "2026-12-10T00:00:00", "2027-06-30T23:59:59"
N_SIGMA_GRID = 20.0
DCHI2_ALIAS = 30.0
GAIA_EXPTIME_D = 4.4 / 86400  # one pass over an AF CCD: nearly instantaneous integration
TESS_PIX_ARCSEC = 21.0
BLUE, ORANGE, INK, MUTED = "#257de0", "#f47230", "#1f1f1f", "#6b6b6b"


# ---------------------------------------------------------------- inputs


def open_db() -> tuple[duckdb.DuckDBPyConnection, str]:
    path = CTX.db_path
    for _ in range(8):
        try:
            return duckdb.connect(str(path), read_only=True), str(path.relative_to(CTX.root))
        except duckdb.IOException:
            time.sleep(30)
    return duckdb.connect(str(DB_COPY), read_only=True), f"{DB_COPY} (copy: live DB locked)"


def tess_fit(con: duckdb.DuckDBPyConnection) -> dict[str, tuple[float, float, float]]:
    rows = con.execute(
        "SELECT name, value, err_lo, err_hi FROM metrics_latest "
        "WHERE cand_id = ? AND test = 'transit_fit'",
        [CAND],
    ).fetchall()
    out = {r[0]: (float(r[1]), float(r[2] or np.nan), float(r[3] or np.nan)) for r in rows}
    need = ("period", "t0", "rp", "b", "a_rs", "inc", "depth_fit", "t14", "Rp_rjup")
    missing = [k for k in need if k not in out]
    if missing:
        raise SystemExit(f"metrics_latest: missing values {missing}")
    return out


def stellar() -> dict[str, float]:
    for f in sorted((CTX.root / "data/raw/gaia/ap_xp").glob("*.vot")):
        t = Table.read(f, format="votable")
        col = "source_id" if "source_id" in t.colnames else t.colnames[0]
        m = t[np.asarray([int(x) == SOURCE_ID for x in t[col]])]
        if len(m):
            r = m[0]
            keys = ("teff_gspphot", "logg_gspphot", "mh_gspphot", "radius_flame", "mass_flame")
            return {k: float(r[k]) for k in keys}
    raise SystemExit("GSP-Phot/FLAME not found in the gaia/ap_xp cache")


def vizier_ld(table: str, teff: float, logg: float) -> Table:
    server = CTX.settings.require_str("novelty.vizier_server")
    filters = {"Teff": f"{teff - 750:.0f}..{teff + 750:.0f}", "logg": "3.5..5.0"}
    key = f"{table.replace('/', '_').replace('+', '')}_{filters['Teff']}"

    def fetch() -> bytes:
        from astroquery.vizier import Vizier

        v = Vizier(columns=["**"], row_limit=-1, column_filters=filters, vizier_server=server)
        t = v.get_catalogs(table)[0]
        buf = io.BytesIO()
        t.write(buf, format="votable")
        return buf.getvalue()

    origin = {"server": server, "table": table, "filters": filters}
    cached = CTX.cache.get_or_fetch("vizier", "ld_claret", key, "vot", fetch, origin)
    return Table.read(io.BytesIO(cached.read_bytes()), format="votable")


def interp_ld(t: Table, teff: float, logg: float, z: float, a_col: str, b_col: str) -> list[float]:
    from scipy.interpolate import griddata

    vel = "Vel" if "Vel" in t.colnames else "xi"
    sel = (np.abs(np.asarray(t["Z"], float) - z) < 1e-6) & (np.abs(np.asarray(t[vel]) - 2.0) < 1e-6)
    pts = np.c_[np.asarray(t["Teff"][sel], float) / 1000.0, np.asarray(t["logg"][sel], float)]
    out = []
    for c in (a_col, b_col):
        v = griddata(pts, np.asarray(t[c][sel], float), [(teff / 1000.0, logg)], method="linear")
        out.append(float(v[0]))
    if not all(np.isfinite(out)):
        raise SystemExit(f"limb darkening outside the grid: {a_col} Z={z}")
    return out


FLAG_BIT = 4096  # transit_acq_flags bit carried by the only 2 out-of-transit G dips


def gaia_bands(
    clean: bool, removed: dict[str, Any]
) -> dict[str, tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]]:
    """Normalised G/BP/RP series. `clean`: removes (1) the passes whose `transit_acq_flags`
    has the FLAG_BIT bit and (2) brightenings > 5 robust σ above the median (a transit never
    makes the star brighter). Dips are never removed."""
    tab = epochs(SOURCE_ID, REGION_HINT).to_pandas()
    zp = CTX.settings.require_float("gaia.time_zero_point_jd")
    out = {}
    for band, p in (("G", "g"), ("BP", "bp"), ("RP", "rp")):
        t = tab[f"{p}_obs_time"].to_numpy(float)
        f = tab[f"{p}_flux"].to_numpy(float)
        e = tab[f"{p}_flux_error"].to_numpy(float)
        mag = tab[f"{p}_mag"].to_numpy(float)
        ok = np.isfinite(t) & np.isfinite(f) & np.isfinite(e) & (e > 0) & np.isfinite(mag)
        acq = tab["transit_acq_flags"].to_numpy()
        if clean:
            med0 = float(np.median(f[ok]))
            rs = 1.4826 * float(np.median(np.abs(f[ok] / med0 - 1)))
            flagged = ok & ((acq & FLAG_BIT) != 0)
            bright = ok & (f / med0 - 1 > 5 * rs)
            removed[band] = {"flag_bit": int(flagged.sum()), "bright_5sigma": int(bright.sum())}
            ok &= ~flagged & ~bright
        med = float(np.median(f[ok]))
        flags = acq[ok]
        out[band] = (gaia_to_bjd_tdb(t[ok], zp), f[ok] / med, e[ok] / med, flags)
    return out


def qlp(sector: int) -> tuple[Path, str, dict[str, Any]]:
    key = f"hlsp_qlp_tess_ffi_s{sector:04d}-{TIC:016d}_tess_v01_llc.fits"
    cached = CTX.cache.lookup("mast", "tess_files", key, "fits")
    if cached is None:
        raise SystemExit(f"QLP sector {sector} not found in the cache")
    with fits.open(cached.path, memmap=False) as h:
        hdr = {**dict(h[0].header), **dict(h[1].header)}
    return cached.path, cached.sha256, hdr


def qlp_lightcurves(column: str) -> list[LightCurve]:
    lcs = []
    for s in SECTORS:
        path, sha, _ = qlp(s)
        with fits.open(path, memmap=False) as h:
            d = h[1].data
            t = np.asarray(d["TIME"], float)
            f = np.asarray(d[column], float)
            e = np.asarray(d["KSPSAP_FLUX_ERR"], float)
            q = np.asarray(d["QUALITY"])
            dt = float(h[1].header.get("TIMEDEL", np.nan))
        ok = np.isfinite(t) & np.isfinite(f) & (q == 0)
        med = float(np.nanmedian(f[ok]))
        e = np.where(np.isfinite(e[ok]), e[ok], np.nanstd(f[ok]))
        lcs.append(LightCurve("QLP", s, btjd_to_bjd_tdb(t[ok]), f[ok] / med, e / med, dt, sha))
    return lcs


def detrended(column: str, period: float, t0: float, t14: float) -> lcmod.Prepared:
    lcs = qlp_lightcurves(column)
    from exohunter.vetting import Thresholds

    th = Thresholds(CTX.thresholds, "detect")
    window = lcmod.window_length(t14, th.f("min_window_d"), th.f("window_durations"))
    t, *_ = lcmod.stitch(lcs)
    return lcmod.detrend(lcs, window, lcmod.in_transit(t, period, t0, 1.5 * t14))


# ---------------------------------------------------------------- model


@dataclass
class Shape:
    rp: float
    a_rs: float
    b: float
    period: float

    def model(
        self,
        dt: np.ndarray,
        u: list[float],
        exptime: float,
        rp: float | None = None,
        b: float | None = None,
    ) -> np.ndarray:
        import batman

        p = batman.TransitParams()
        p.t0, p.per, p.rp, p.a = 0.0, self.period, rp if rp is not None else self.rp, self.a_rs
        bb = b if b is not None else self.b
        p.inc = math.degrees(math.acos(min(bb / self.a_rs, 1.0)))
        p.ecc, p.w, p.limb_dark, p.u = 0.0, 90.0, "quadratic", list(u)
        ss = 7 if exptime > 0.01 else 1
        m = batman.TransitModel(p, dt, supersample_factor=ss, exp_time=exptime if ss > 1 else 0.0)
        return np.asarray(m.light_curve(p), float)


@dataclass
class Dataset:
    name: str
    t: np.ndarray
    f: np.ndarray
    e: np.ndarray
    grid: np.ndarray  # dt (days) of the template
    m: np.ndarray  # template m_X(dt), k = 1
    scale: float = 1.0  # factor on χ² (1 / reduced χ²)
    flags: np.ndarray | None = None  # transit_acq_flags (Gaia)


def phase_dt(t: np.ndarray, period: Any, t0: Any) -> np.ndarray:
    return np.mod(t - t0 + 0.5 * period, period) - 0.5 * period


def linfit(d: Dataset, x: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """f = a + c·x with x = 1 − m; returns χ², a, k = −c/a, χ² without transit. k ≥ 0 enforced."""
    w = 1.0 / d.e**2
    s0, sy, syy = w.sum(), (w * d.f).sum(), (w * d.f**2).sum()
    sx, sxx, sxy = (x * w).sum(-1), (x * x * w).sum(-1), (x * w * d.f).sum(-1)
    det = s0 * sxx - sx**2
    with np.errstate(divide="ignore", invalid="ignore"):
        a = (sxx * sy - sx * sxy) / det
        c = (s0 * sxy - sx * sy) / det
        chi = syy - a * sy - c * sxy
    null = syy - sy**2 / s0
    bad = ~(det > 1e-9 * s0 * np.maximum(sxx, 1e-300)) | ~np.isfinite(c) | (c > 0)
    a = np.where(bad, sy / s0, a)
    c = np.where(bad, 0.0, c)
    chi = np.where(bad, null, chi)
    return chi, a, -c / a, np.full_like(chi, null)


def x_of(d: Dataset, period: Any, t0: Any) -> np.ndarray:
    dt = phase_dt(d.t, period, t0)
    return 1.0 - np.interp(dt, d.grid, d.m, left=1.0, right=1.0)


def k_error(d: Dataset, x: np.ndarray) -> tuple[float, float, float]:
    """k and its error (errors inflated by √χ²r), ephemeris fixed."""
    _chi, a, k, _ = linfit(d, x)
    w = 1.0 / d.e**2
    mat = np.array([[w.sum(), (x * w).sum()], [(x * w).sum(), (x * x * w).sum()]])
    cov = np.linalg.inv(mat) / d.scale
    c = -float(k) * float(a)
    g = np.array([c / float(a) ** 2, -1.0 / float(a)])
    return float(k), float(math.sqrt(g @ cov @ g)), float(a)


# ---------------------------------------------------------------- analyses


def model_free(d: Dataset, period: float, t0: float, t14: float) -> dict[str, Any]:
    dt = phase_dt(d.t, period, t0)
    inn = np.abs(dt) < 0.5 * t14
    out = np.abs(dt) > t14
    base = float(np.median(d.f[out]))
    sd = float(np.std(d.f[out] / base, ddof=1))
    n_in, n_out = int(inn.sum()), int(out.sum())
    depth = 1.0 - float(np.mean(d.f[inn])) / base if n_in else float("nan")
    sig = sd * math.sqrt(1.0 / max(n_in, 1) + 1.0 / n_out)
    resid = (d.f[out] - base) / d.e[out]
    return {
        "n_in": n_in,
        "n_out": n_out,
        "depth": depth,
        "sigma": sig,
        "snr": depth / sig,
        "scatter_oot": sd,
        "median_formal_err": float(np.median(d.e[out] / base)),
        "chi2r_oot": float((resid**2).sum() / (n_out - 1)),
        "in_dt_h": sorted(round(float(x) * 24, 3) for x in dt[inn]),
    }


def ephemeris_grid(
    ds: list[Dataset], p0: float, sp: float, t0: float, st: float, dp: float, dtt: float
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    ps = np.arange(p0 - N_SIGMA_GRID * sp, p0 + N_SIGMA_GRID * sp + dp / 2, dp)
    ts = np.arange(t0 - N_SIGMA_GRID * st, t0 + N_SIGMA_GRID * st + dtt / 2, dtt)
    chi = np.empty((len(ds), len(ps), len(ts)))
    for i, p in enumerate(ps):
        for j, d in enumerate(ds):
            chi[j, i] = linfit(d, x_of(d, p, ts[:, None]))[0]
    return ps, ts, chi


def moments(ps: np.ndarray, ts: np.ndarray, chi2: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    w = np.exp(-0.5 * (chi2 - chi2.min()))
    w /= w.sum()
    pp, tt = np.meshgrid(ps, ts, indexing="ij")
    mean = np.array([(w * pp).sum(), (w * tt).sum()])
    dp, dt = pp - mean[0], tt - mean[1]
    cov = np.array(
        [[(w * dp * dp).sum(), (w * dp * dt).sum()], [(w * dp * dt).sum(), (w * dt * dt).sum()]]
    )
    return mean, cov


def local_minima(prof: np.ndarray, order: int = 3) -> list[int]:
    idx = []
    for i in range(len(prof)):
        lo, hi = max(0, i - order), min(len(prof), i + order + 1)
        if prof[i] == prof[lo:hi].min() and (i == 0 or prof[i] < prof[i - 1]):
            idx.append(i)
    return idx


def bjd_to_utc(bjd: np.ndarray, ra: float, dec: float) -> Any:
    import astropy.units as u
    from astropy.coordinates import EarthLocation, SkyCoord
    from astropy.time import Time

    coord = SkyCoord(ra * u.deg, dec * u.deg)
    geo = EarthLocation.from_geocentric(0.0, 0.0, 0.0, unit=u.m)
    tb = Time(bjd, format="jd", scale="tdb")
    tg = Time(bjd, format="jd", scale="tdb", location=geo)
    for _ in range(3):
        tg = Time(tb - tg.light_travel_time(coord, kind="barycentric"), location=geo)
    return tg.utc


def neighbours(ra: float, dec: float, g_target: float) -> dict[str, Any]:
    f = CTX.root / "data/raw/gaia/gaia_cone_triceratops"
    for p in sorted(f.glob("*.vot")):
        meta = json.loads(Path(f"{p}.meta.json").read_text())
        adql = meta.get("origin", {}).get("adql", "")
        if f"{ra:.5f}"[:8] not in adql:
            continue
        t = Table.read(p, format="votable")
        sid = np.asarray(t["SOURCE_ID"] if "SOURCE_ID" in t.colnames else t["source_id"], int)
        g = np.asarray(t["phot_g_mean_mag"], float)
        cosd = math.cos(math.radians(dec))
        sep = 3600 * np.hypot((np.asarray(t["ra"], float) - ra) * cosd, np.asarray(t["dec"]) - dec)
        nb = (sid != SOURCE_ID) & np.isfinite(g)
        rel = 10 ** (-0.4 * (g - g_target))
        out: dict[str, Any] = {"file": str(p.relative_to(CTX.root)), "radius_arcsec": None}
        out["radius_arcsec"] = float(sep.max())
        for npx in (1, 2, 3):
            s = nb & (sep < npx * TESS_PIX_ARCSEC)
            out[f"ratio_{npx}px"] = float(rel[s].sum())
            out[f"n_{npx}px"] = int(s.sum())
        j = np.argmin(np.where(nb, sep, np.inf))
        out["closest_sep"] = float(sep[j])
        out["closest_dg"] = float(g[j] - g_target)
        bright = nb & (sep < 3 * TESS_PIX_ARCSEC)
        order = np.argsort(-rel[bright])[:5]
        out["brightest_3px"] = [
            {
                "source_id": int(sid[bright][i]),
                "sep": float(sep[bright][i]),
                "dG": float(g[bright][i] - g_target),
            }
            for i in order
        ]
        return out
    return {}


# ---------------------------------------------------------------- main


def analyse(clean: bool) -> tuple[dict[str, Any], tuple[Any, ...]]:
    con, db_used = open_db()
    fit = tess_fit(con)
    star_row = con.execute(
        "SELECT ra, dec, phot_g_mean_mag FROM stars WHERE gaia_dr4_id = ?", [SOURCE_ID]
    ).fetchone()
    con.close()
    assert star_row is not None
    ra, dec, gmag = (float(x) for x in star_row)
    per, t0_db = fit["period"][0], fit["t0"][0]
    sp = 0.5 * (fit["period"][1] + fit["period"][2])
    st = 0.5 * (fit["t0"][1] + fit["t0"][2])
    t14 = fit["t14"][0] / 24.0
    shape = Shape(fit["rp"][0], fit["a_rs"][0], fit["b"][0], per)

    sp_star = stellar()
    teff, logg, mh = sp_star["teff_gspphot"], sp_star["logg_gspphot"], sp_star["mh_gspphot"]
    tg = vizier_ld("VI/154/table7", teff, logg)
    tt = vizier_ld("J/A+A/600/A30/table25", teff, logg)
    zs_g = sorted({round(float(z), 3) for z in tg["Z"]})
    z_alt = min(zs_g, key=lambda z: abs(z - mh))
    ld: dict[str, dict[float, list[float]]] = {}
    for z in sorted({0.0, z_alt}):
        for band in ("G", "BP", "RP"):
            ld.setdefault(band, {})[z] = interp_ld(
                tg, teff, logg, z, f"a_ga{band}_", f"b_ga{band}_"
            )
        ld.setdefault("TESS", {})[z] = interp_ld(tt, teff, logg, z, "aLSM", "bLSM")
    u = {b: v[0.0] for b, v in ld.items()}

    # Templates (k = 1).
    grid = np.linspace(-0.5, 0.5, 4321)
    tess_exp = float(qlp(SECTORS[0])[2].get("TIMEDEL", 0.0208333))
    tmpl = {b: shape.model(grid, u[b], GAIA_EXPTIME_D) for b in ("G", "BP", "RP")}
    tmpl["TESS"] = shape.model(grid, u["TESS"], tess_exp)

    removed: dict[str, Any] = {}
    gaia = gaia_bands(clean, removed)
    prep = detrended("KSPSAP_FLUX", per, t0_db, t14)
    near = np.abs(phase_dt(prep.time, per, t0_db)) < 0.35
    ds = [
        Dataset(b, gaia[b][0], gaia[b][1], gaia[b][2], grid, tmpl[b], flags=gaia[b][3])
        for b in ("G", "BP", "RP")
    ]
    ds.append(
        Dataset("TESS", prep.time[near], prep.flux[near], prep.flux_err[near], grid, tmpl["TESS"])
    )

    # Reference epoch at the centre of the TESS data (decorrelates P and T0 on the TESS side).
    ep_tess = np.round((ds[3].t - t0_db) / per)
    e_ref = int(np.round(np.median(ep_tess)))
    t_ref = t0_db + e_ref * per

    # (b) coarse grid over ±20 σ, two passes (raw χ², then inflated per data set).
    dp, dtt = 5e-7, 4e-4
    ps, ts, chi = ephemeris_grid(ds, per, sp, t_ref, st, dp, dtt)
    tot = chi.sum(0)
    i, j = np.unravel_index(np.argmin(tot), tot.shape)
    for k, d in enumerate(ds):
        dof = len(d.t) - 2
        d.scale = 1.0 / max(1.0, float(chi[k, i, j]) / dof)
    scaled = sum(chi[k] * ds[k].scale for k in range(len(ds)))
    prof = scaled.min(1)
    gmin = float(prof.min())
    minima = [m for m in local_minima(prof) if prof[m] - gmin < DCHI2_ALIAS]
    alias_rows = []
    for m in minima:
        jj = int(np.argmin(scaled[m]))
        alias_rows.append(
            {
                "P": float(ps[m]),
                "dP_sigma_tess": float((ps[m] - per) / sp),
                "T0": float(ts[jj]),
                "dchi2": float(prof[m] - gmin),
                "edge": bool(jj in (0, len(ts) - 1) or m in (0, len(ps) - 1)),
            }
        )
    mean_c, cov_c = moments(ps, ts, scaled)

    # Fine grid around the maximum: ±8 σ (of the coarse grid).
    sp_c, st_c = math.sqrt(cov_c[0, 0]), math.sqrt(cov_c[1, 1])
    fp = np.linspace(mean_c[0] - 8 * max(sp_c, dp), mean_c[0] + 8 * max(sp_c, dp), 161)
    ft = np.linspace(mean_c[1] - 8 * max(st_c, dtt), mean_c[1] + 8 * max(st_c, dtt), 161)
    fchi = np.zeros((len(fp), len(ft)))
    for a_, p in enumerate(fp):
        for d in ds:
            fchi[a_] += linfit(d, x_of(d, p, ft[:, None]))[0] * d.scale
    mean, cov = moments(fp, ft, fchi)
    p_j, t_j = float(mean[0]), float(mean[1])
    sp_j, st_j = math.sqrt(cov[0, 0]), math.sqrt(cov[1, 1])
    rho = float(cov[0, 1] / (sp_j * st_j))
    w_edge = np.exp(-0.5 * (fchi - fchi.min()))
    edge_mass = float((w_edge[[0, -1], :].sum() + w_edge[:, [0, -1]].sum()) / w_edge.sum())

    # (a) per band, at the joint ephemeris.
    band_res: dict[str, Any] = {}
    for d in ds:
        x = x_of(d, p_j, t_j)
        chi_b, _, _, null = linfit(d, x)
        k, sk, a0 = k_error(d, x)
        mf = model_free(d, p_j, t_j, t14)
        band_res[d.name] = {
            **mf,
            "n": len(d.t),
            "k": k,
            "k_err": sk,
            "F0": a0,
            "chi2r_fit": float(chi_b) / (len(d.t) - 2),
            "err_inflation": 1.0 / math.sqrt(d.scale),
            "dchi2_transit": float(null - chi_b) * d.scale,
        }
        if d.name in gaia:
            dt_in = np.abs(phase_dt(d.t, p_j, t_j)) < 0.5 * t14
            band_res[d.name]["acq_flags_in"] = sorted(int(v) for v in gaia[d.name][3][dt_in])

    # (c) expected central depths (rp, b from the TESS fit; correlations ignored).
    rng = np.random.default_rng(1)
    n_mc = 2000
    rp_s = fit["rp"][0] + 0.5 * (fit["rp"][1] + fit["rp"][2]) * rng.standard_normal(n_mc)
    b_s = np.abs(fit["b"][0] + 0.5 * (fit["b"][1] + fit["b"][2]) * rng.standard_normal(n_mc))
    b_s = np.minimum(b_s, 0.95 * shape.a_rs)
    expected: dict[str, Any] = {}
    zero = np.array([0.0])
    for band in ("G", "BP", "RP", "TESS"):
        for z, uu in ld[band].items():
            nom = 1.0 - shape.model(zero, uu, GAIA_EXPTIME_D)[0]
            row = {"u": uu, "central": float(nom)}
            if z == 0.0:
                mc = np.array(
                    [
                        1 - shape.model(zero, uu, GAIA_EXPTIME_D, r, bb)[0]
                        for r, bb in zip(rp_s[:400], b_s[:400], strict=True)
                    ]
                )
                row["central_p16_p84"] = [float(v) for v in np.percentile(mc, [16, 84])]
            if band == "TESS":
                row["central_smeared_30min"] = float(1.0 - shape.model(zero, uu, tess_exp)[0])
            expected.setdefault(band, {})[str(z)] = row

    # Measured central depths = k × expected (Z = 0).
    def central(band: str) -> tuple[float, float]:
        e0 = expected[band]["0.0"]["central"]
        return band_res[band]["k"] * e0, band_res[band]["k_err"] * e0

    kG, sG = band_res["G"]["k"], band_res["G"]["k_err"]
    kT, sT = band_res["TESS"]["k"], band_res["TESS"]["k_err"]
    ratio = kG / kT
    s_ratio = ratio * math.hypot(sG / kG, sT / kT)
    extra_dil = 1.0 - kT / kG
    s_dil = (kT / kG) * math.hypot(sG / kG, sT / kT)
    rp_rjup = fit["Rp_rjup"][0]
    rp_corr = rp_rjup * math.sqrt(ratio)
    s_rp_corr = rp_corr * math.hypot(
        0.5 * s_ratio / ratio, 0.5 * (fit["Rp_rjup"][1] + fit["Rp_rjup"][2]) / rp_rjup
    )
    kBP, sBP = band_res["BP"]["k"], band_res["BP"]["k_err"]
    kRP, sRP = band_res["RP"]["k"], band_res["RP"]["k_err"]
    chroma = (kBP - kRP) / math.hypot(sBP, sRP)
    mfb, mfr = band_res["BP"], band_res["RP"]
    chroma_mf = (mfb["depth"] - mfr["depth"]) / math.hypot(mfb["sigma"], mfr["sigma"])

    # QLP apertures and SAP flux (detrended here): does the depth depend on the aperture?
    aperture: dict[str, Any] = {}
    for col in ("KSPSAP_FLUX_SML", "KSPSAP_FLUX", "KSPSAP_FLUX_LAG", "SAP_FLUX"):
        pr = detrended(col, per, t0_db, t14)
        nr = np.abs(phase_dt(pr.time, per, t0_db)) < 0.35
        d = Dataset(col, pr.time[nr], pr.flux[nr], pr.flux_err[nr], grid, tmpl["TESS"])
        x = x_of(d, p_j, t_j)
        d.scale = 1.0 / max(1.0, float(linfit(d, x)[0]) / (len(d.t) - 2))
        k, sk, _ = k_error(d, x)
        aperture[col] = {"k": k, "k_err": sk, "n": len(d.t)}
    headers = {}
    for s in SECTORS:
        hdr = qlp(s)[2]
        keys = ("BESTAP", "SMALLAP", "LARGEAP", "KSPPENCO", "KSPBSMIN", "KSPBSMAX", "CALIB")
        headers[s] = {k: hdr.get(k) for k in keys}
        found = [k for k in hdr if any(x in k for x in ("CROWD", "FLFR", "DILU", "CONTAM"))]
        headers[s]["dilution_keywords"] = found
    nbs = neighbours(ra, dec, gmag)

    # Gaia: catalogue ephemeris (vari_planetary_transit, bulk file).
    import pyarrow.parquet as pq

    vpt_path = next((CTX.root / "data/raw/gaia/vpt_bulk").glob("*31323_001_001*.parquet"))
    vt = pq.read_table(vpt_path).to_pandas()
    vrow = vt[vt.source_id == SOURCE_ID].iloc[0]
    zp = CTX.settings.require_float("gaia.time_zero_point_jd")
    vpt = {
        "period": float(vrow.transit_period),
        "t_ref_bjd_tdb": float(gaia_to_bjd_tdb([vrow.transit_reference_time], zp)[0]),
        "depth_mmag": float(vrow.transit_depth),
        "depth_frac": float(1 - 10 ** (-0.4 * vrow.transit_depth / 1000)),
        "duration_d": float(vrow.transit_duration),
        "num_in_transit": int(vrow.num_in_transit),
    }

    # Predictions.
    from astropy.time import Time

    b0 = Time(PRED_START, scale="utc").tdb.jd - 0.01
    b1 = Time(PRED_END, scale="utc").tdb.jd + 0.01
    ns = np.arange(math.ceil((b0 - t_j) / p_j), math.floor((b1 - t_j) / p_j) + 1)
    mids = t_j + ns * p_j
    sig = np.sqrt(cov[1, 1] + ns**2 * cov[0, 0] + 2 * ns * cov[0, 1])
    utc_mid = bjd_to_utc(mids, ra, dec)
    keep = (utc_mid >= Time(PRED_START, scale="utc")) & (utc_mid <= Time(PRED_END, scale="utc"))
    rows = []
    for n, m, s_, um in zip(ns[keep], mids[keep], sig[keep], utc_mid[keep], strict=True):
        rows.append(
            {
                "epoch": int(n + e_ref),
                "mid_bjd_tdb": f"{m:.5f}",
                "mid_sigma_d": f"{s_:.5f}",
                "mid_sigma_min": f"{s_ * 1440:.1f}",
                "mid_utc_geocentric": um.isot[:19],
                "ingress_utc": (um - t14 / 2 * 86400 * __import__("astropy.units").units.s).isot[
                    :19
                ],
                "egress_utc": (um + t14 / 2 * 86400 * __import__("astropy.units").units.s).isot[
                    :19
                ],
                "t14_h": f"{t14 * 24:.2f}",
            }
        )
    res = {
        "inputs": {
            "db": db_used,
            "gaia_epochs": CTX.cache.lookup(
                "gaia", "epoch_photometry_bulk", str(SOURCE_ID), "parquet"
            ).meta,  # type: ignore[union-attr]
            "tess_fit": {k: list(v) for k, v in fit.items()},
            "star": sp_star,
            "ld_z_alt": z_alt,
            "tess_exptime_d": tess_exp,
        },
        "ephemeris": {
            "P": p_j,
            "P_err": sp_j,
            "T0": t_j,
            "T0_err": st_j,
            "cov": cov.tolist(),
            "corr": rho,
            "epoch_ref": e_ref,
            "edge_mass_fine_grid": edge_mass,
            "grid": {
                "dP": dp,
                "dT0": dtt,
                "nP": len(ps),
                "nT0": len(ts),
                "P_range": [float(ps[0]), float(ps[-1])],
                "T0_range": [float(ts[0]), float(ts[-1])],
            },
            "minima": alias_rows,
            "tess_only": {"P": per, "P_err": sp, "t0": t0_db, "t0_err": st},
        },
        "bands": band_res,
        "expected": expected,
        "depth": {
            "ratio_G_TESS": ratio,
            "ratio_err": s_ratio,
            "extra_dilution": extra_dil,
            "extra_dilution_err": s_dil,
            "Rp_rjup_tess": rp_rjup,
            "Rp_rjup_corrected": rp_corr,
            "Rp_rjup_corrected_err": s_rp_corr,
            "chroma_k_sigma": chroma,
            "chroma_model_free_sigma": chroma_mf,
            "central_measured": {b: central(b) for b in ("G", "BP", "RP", "TESS")},
        },
        "apertures": aperture,
        "qlp_headers": {str(k): v for k, v in headers.items()},
        "neighbours": nbs,
        "vpt": vpt,
        "predictions": rows,
        "clean": clean,
        "removed": removed,
        "flagged_epochs": flagged_epochs(gaia, p_j, t_j),
    }
    return res, (ds, prep, p_j, t_j, band_res, grid, tmpl, t14)


def flagged_epochs(gaia: dict[str, Any], p: float, t0: float) -> list[dict[str, Any]]:
    """G passes with FLAG_BIT: relative flux in the three bands (same pass)."""
    tg, fg, _, flg = gaia["G"]
    out = []
    for i in np.flatnonzero((flg & FLAG_BIT) != 0):
        row = {
            "dt_h": float(phase_dt(np.array([tg[i]]), p, t0)[0] * 24),
            "G": float(fg[i]),
            "flags": int(flg[i]),
        }
        for band in ("BP", "RP"):
            tb, fb = gaia[band][0], gaia[band][1]
            j = int(np.argmin(np.abs(tb - tg[i])))
            row[band] = float(fb[j]) if abs(tb[j] - tg[i]) < 0.01 else None
        out.append(row)
    return out


def summary(res: dict[str, Any]) -> str:
    e, b, d = res["ephemeris"], res["bands"], res["depth"]
    out = [f"P = {e['P']:.7f} ± {e['P_err']:.7f} ; T0 = {e['T0']:.5f} ± {e['T0_err']:.5f}"]
    out.append(f"minima Δχ² < {DCHI2_ALIAS}: {[round(m['dchi2'], 1) for m in e['minima']]}")
    for k, r in b.items():
        out.append(
            f"{k}: k = {r['k']:.3f} ± {r['k_err']:.3f}; free {r['depth']:.4f} ± "
            f"{r['sigma']:.4f} (n_in {r['n_in']}) ; χ²r {r['chi2r_fit']:.2f}"
        )
    out.append(f"G/TESS {d['ratio_G_TESS']:.3f} ± {d['ratio_err']:.3f}")
    return "\n".join(out)


def main() -> None:
    res, fig_args = analyse(clean=False)
    alt, _ = analyse(clean=True)
    res["sensitivity_clean"] = {
        "removed": alt["removed"],
        "ephemeris": {k: alt["ephemeris"][k] for k in ("P", "P_err", "T0", "T0_err", "minima")},
        "bands": {
            b: {
                k: alt["bands"][b][k]
                for k in (
                    "n",
                    "n_in",
                    "depth",
                    "sigma",
                    "k",
                    "k_err",
                    "chi2r_fit",
                    "chi2r_oot",
                    "err_inflation",
                    "dchi2_transit",
                )
            }
            for b in alt["bands"]
        },
        "depth": alt["depth"],
    }
    rows = res["predictions"]
    OUT.mkdir(exist_ok=True)
    with (OUT / f"{STEM}_ephemeris.csv").open("w") as fh:
        fh.write(",".join(rows[0]) + "\n")
        for r in rows:
            fh.write(",".join(str(v) for v in r.values()) + "\n")
    (OUT / f"{STEM}.json").write_text(json.dumps(res, indent=1, default=float))
    figure(*fig_args)
    report(res, fig_args[-1])
    print("== all epochs ==")
    print(summary(res))
    print(f"apertures {json.dumps(res['apertures'])}")
    print("== cleaned ==", alt["removed"])
    print(summary(alt))


# ---------------------------------------------------------------- figure


def figure(
    ds: list[Dataset],
    prep: lcmod.Prepared,
    p: float,
    t0: float,
    br: dict[str, Any],
    grid: np.ndarray,
    tmpl: dict[str, np.ndarray],
    t14: float,
) -> None:
    from matplotlib.lines import Line2D

    win = 0.3
    dtt = phase_dt(prep.time, p, t0)
    sel = np.abs(dtt) < win
    edges = np.arange(-win, win + 1e-9, 20 / 1440)
    idx = np.digitize(dtt[sel], edges)
    a_t = br["TESS"]["F0"]
    tb, fb, eb = [], [], []
    for i in range(1, len(edges)):
        m = idx == i
        if m.sum() >= 3:
            tb.append(dtt[sel][m].mean())
            fb.append(prep.flux[sel][m].mean() / a_t)
            eb.append(prep.flux[sel][m].std(ddof=1) / math.sqrt(m.sum()) / a_t)
    tb_h = np.array(tb) * 24
    fig, axes = plt.subplots(3, 1, figsize=(7.5, 10), sharex=True, constrained_layout=True)
    g_h = grid * 24
    mt = 1 - br["TESS"]["k"] * (1 - tmpl["TESS"])
    for ax, d in zip(axes, ds[:3], strict=True):
        r = br[d.name]
        dt = phase_dt(d.t, p, t0)
        s = np.abs(dt) < win
        infl = r["err_inflation"]
        ax.errorbar(
            tb_h,
            fb,
            eb,
            fmt="s",
            ms=4,
            color=ORANGE,
            ecolor=ORANGE,
            elinewidth=1,
            alpha=0.8,
            zorder=2,
        )
        ax.plot(g_h, mt, color=ORANGE, lw=1.5, ls="--", zorder=2)
        fl = np.zeros(len(d.t), bool) if d.flags is None else (d.flags & FLAG_BIT) != 0
        for sub, face in ((s & ~fl, BLUE), (s & fl, "white")):
            if sub.any():
                ax.errorbar(
                    dt[sub] * 24,
                    d.f[sub] / r["F0"],
                    d.e[sub] / r["F0"] * infl,
                    fmt="o",
                    ms=8,
                    color=BLUE,
                    mfc=face,
                    mec=BLUE if face == "white" else "white",
                    mew=1.5,
                    ecolor=BLUE,
                    elinewidth=1.5,
                    zorder=4,
                )
        ax.plot(g_h, 1 - r["k"] * (1 - tmpl[d.name]), color=BLUE, lw=2, zorder=3)
        for x in (-t14 / 2 * 24, t14 / 2 * 24):
            ax.axvline(x, color=MUTED, lw=0.8, ls=":", zorder=1)
        ax.set_title(
            f"Gaia {d.name}: depth scale k = {r['k']:.2f} ± {r['k_err']:.2f}; "
            f"{int(s.sum())} of {len(d.t)} epochs shown; error bars x{infl:.2f}",
            loc="left",
            fontsize=10,
            color=INK,
        )
        ax.set_ylabel("Relative flux", color=INK)
        ax.grid(alpha=0.25, lw=0.6)
        for sp in ("top", "right"):
            ax.spines[sp].set_visible(False)
    axes[-1].set_xlim(-win * 24, win * 24)
    axes[-1].set_xlabel("Hours from mid-transit (joint Gaia + TESS ephemeris)", color=INK)
    handles = [
        Line2D([], [], marker="o", ls="", ms=8, color=BLUE, mec="white", label="Gaia epochs"),
        Line2D(
            [],
            [],
            marker="o",
            ls="",
            ms=8,
            color=BLUE,
            mfc="white",
            label=f"Gaia epochs with acquisition flag bit {FLAG_BIT}",
        ),
        Line2D(
            [], [], color=BLUE, lw=2, label="Gaia model: TESS shape, band limb darkening, depth x k"
        ),
        Line2D(
            [],
            [],
            marker="s",
            ls="",
            ms=5,
            color=ORANGE,
            label="TESS QLP S16, S17, S24 (20-min bins)",
        ),
        Line2D([], [], color=ORANGE, lw=1.5, ls="--", label="TESS model"),
        Line2D([], [], color=MUTED, lw=0.8, ls=":", label="T14 from the TESS fit"),
    ]
    fig.legend(handles=handles, loc="outside lower center", ncol=2, fontsize=8, frameon=False)
    fig.suptitle(
        "TIC 388560514 = Gaia DR4 2008099972007162368: Gaia epoch photometry folded",
        fontsize=11,
        color=INK,
    )
    fig.savefig(OUT / f"{STEM}.png", dpi=150)
    plt.close(fig)


# ---------------------------------------------------------------- report


def pct(x: float, nd: int = 2) -> str:
    return f"{100 * x:.{nd}f}%"


def report(r: dict[str, Any], t14: float) -> None:
    e = r["ephemeris"]
    b = r["bands"]
    dep = r["depth"]
    ex = r["expected"]
    fit = r["inputs"]["tess_fit"]
    star = r["inputs"]["star"]
    gm = r["inputs"]["gaia_epochs"]
    o = gm["origin"]
    z_alt = r["inputs"]["ld_z_alt"]
    L: list[str] = []
    w = L.append
    w("# TIC 388560514 = Gaia DR4 2008099972007162368: the transit in Gaia epoch photometry")
    w("")
    w(
        "All numbers in this file are written by `studies/gaia_transits/gaia_transit_check.py`; "
        "the machine-readable version is `reports/gaia_epochs_TIC388560514.json`."
    )
    w("")
    w("## Data")
    w("")
    w(
        f"- **Gaia DR4 epoch photometry**: {gm['size']} bytes, SHA-256 `{gm['sha256']}`, "
        f"from the ESA bulk-download repository (DataLink returned HTTP 503 on 6 December 2026). "
        f"File `{o['file_url']}`, row group {o['row_group']} of {o['num_row_groups']} "
        f"({o['row_group_rows']} rows, of which this source's rows were kept); "
        f"{o['bytes_fetched_total']} bytes read in total with HTTP range requests "
        f"(Parquet footers of {len(o['files_scanned'])} files + one row group). "
        "Script: `studies/gaia_transits/gaia_epochs_bulk.py`."
    )
    w(
        f"- Epochs used (finite flux and magnitude): G {b['G']['n']}, BP {b['BP']['n']}, "
        f"RP {b['RP']['n']}. Times: BJD(TCB) − 2455197.5 converted to BJD_TDB. No flag-based "
        "rejection was applied (the meaning of the `transit_acq_flags` bits was not checked); "
        "the flags of in-transit epochs are listed below."
    )
    w(
        f"- **TESS**: QLP light curves of sectors 16, 17, 24 (30-min cadence, KSPSAP flux, "
        f"quality = 0), biweight-detrended with the transits masked. Transit shape from the "
        f"exohunter batman + emcee fit (`metrics_latest`, `{r['inputs']['db']}`): "
        f"Rp/R* = {fit['rp'][0]:.4f} (−{fit['rp'][1]:.4f}/+{fit['rp'][2]:.4f}), "
        f"b = {fit['b'][0]:.2f} (−{fit['b'][1]:.2f}/+{fit['b'][2]:.2f}), "
        f"a/R* = {fit['a_rs'][0]:.2f}, T14 = {fit['t14'][0]:.2f} h, "
        f"P = {fit['period'][0]:.6f} ± {0.5 * (fit['period'][1] + fit['period'][2]):.6f} d, "
        f"T0 = {fit['t0'][0]:.5f} ± {0.5 * (fit['t0'][1] + fit['t0'][2]):.5f} BJD_TDB."
    )
    w(
        f"- **Star** (Gaia DR4 GSP-Phot / FLAME): Teff = {star['teff_gspphot']:.0f} K, "
        f"log g = {star['logg_gspphot']:.2f}, [M/H] = {star['mh_gspphot']:+.2f}, "
        f"R = {star['radius_flame']:.3f} R☉, M = {star['mass_flame']:.3f} M☉."
    )
    w(
        "- **Limb darkening** (quadratic, ATLAS, least-squares method, ξ = 2 km/s, interpolated "
        "in Teff and log g, solar metallicity): Claret (2019) VizieR VI/154 for G, BP, RP; "
        "Claret (2017) J/A+A/600/A30 for TESS. "
        + ", ".join(
            f"{band}: u1 = {ex[band]['0.0']['u'][0]:.3f}, u2 = {ex[band]['0.0']['u'][1]:.3f}"
            for band in ("G", "BP", "RP", "TESS")
        )
        + "."
    )
    w("")
    w("## Method")
    w("")
    w(
        "The transit shape (Rp/R*, a/R*, b) is fixed to the TESS fit. For each data set X "
        "(G, BP, RP, TESS), the flux is modelled as F0 × [1 − k × (1 − m_X(t))], where m_X is "
        "the batman model with the limb darkening of band X (TESS: integrated over 30 min; "
        "Gaia: instantaneous). F0 and the depth scale k ≥ 0 are fitted linearly for each band; "
        "**k = 1 means the depth expected from the TESS fit**. Period and mid-time are scanned "
        f"on a grid covering ±{N_SIGMA_GRID:.0f} σ of the TESS values "
        f"({e['grid']['nP']} × {e['grid']['nT0']} points, steps {e['grid']['dP']:.1e} d and "
        f"{e['grid']['dT0']:.1e} d), then on a finer grid around the best solution. The errors of "
        "each data set are inflated by √(reduced χ²) at the best fit (never deflated). P and T0 "
        "are the posterior means over the grid (flat priors; F0 and k profiled), with the "
        "covariance from the same weights."
    )
    w("")
    w("## (a) Transit in each Gaia band")
    w("")
    w(
        "Model-free depth: 1 − mean(in-transit) / median(out-of-transit), in transit = "
        f"|Δt| < T14/2 = {t14 * 12:.2f} h, out of transit = |Δt| > T14; uncertainty from the "
        "out-of-transit scatter (not the formal errors)."
    )
    w("")
    w(
        "| Band | Epochs | In transit | Depth (model-free) | S/N | Out-of-transit scatter | "
        "Median formal error | Reduced χ² (out of transit, formal errors) | Depth scale k | "
        "Central depth (k × expected) | Δχ² transit vs flat |"
    )
    w("| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
    for band in ("G", "BP", "RP", "TESS"):
        x = b[band]
        c, sc = dep["central_measured"][band]
        w(
            f"| {band} | {x['n']} | {x['n_in']} | {pct(x['depth'])} ± {pct(x['sigma'])} | "
            f"{x['snr']:.1f} | {pct(x['scatter_oot'], 3)} | {pct(x['median_formal_err'], 3)} | "
            f"{x['chi2r_oot']:.2f} | {x['k']:.3f} ± {x['k_err']:.3f} | {pct(c)} ± {pct(sc)} | "
            f"{x['dchi2_transit']:.1f} |"
        )
    w("")
    w(
        "TESS model-free depth is smeared by the 30-min integration; the TESS row is the reference "
        "(k should be close to 1 by construction)."
    )
    w("")
    for band in ("G", "BP", "RP"):
        w(
            f"- {band}: in-transit epochs at Δt = "
            + ", ".join(f"{v:+.2f}" for v in b[band]["in_dt_h"])
            + f" h; `transit_acq_flags` = {b[band]['acq_flags_in']}."
        )
    w("")
    w(
        f"**Chromaticity.** BP vs RP depth scale: k_BP − k_RP = "
        f"{b['BP']['k'] - b['RP']['k']:+.3f} ± {math.hypot(b['BP']['k_err'], b['RP']['k_err']):.3f}"
        f" ({dep['chroma_k_sigma']:+.1f} σ). Model-free BP − RP depth: "
        f"{pct(b['BP']['depth'] - b['RP']['depth'])} ({dep['chroma_model_free_sigma']:+.1f} σ). "
        + (
            "The transit is achromatic within the errors (|difference| < 3 σ)."
            if abs(dep["chroma_k_sigma"]) < 3
            else "**The BP and RP depths differ by more than 3 σ.**"
        )
    )
    w("")
    w("## (b) Joint Gaia + TESS ephemeris")
    w("")
    w(f"- **P = {e['P']:.7f} ± {e['P_err']:.7f} d**")
    w(
        f"- **T0 = {e['T0']:.5f} ± {e['T0_err']:.5f} BJD_TDB** (epoch {e['epoch_ref']} of the "
        "TESS ephemeris, chosen near the middle of the TESS data)"
    )
    w(
        f"- Covariance: var(P) = {e['cov'][0][0]:.3e} d², var(T0) = {e['cov'][1][1]:.3e} d², "
        f"cov(P, T0) = {e['cov'][0][1]:.3e} d² (correlation {e['corr']:+.2f})."
    )
    w(
        f"- For comparison: TESS alone P = {e['tess_only']['P']:.6f} ± "
        f"{e['tess_only']['P_err']:.6f} d; Gaia DR4 `vari_planetary_transit` P = "
        f"{r['vpt']['period']:.6f} d (no uncertainty in the table), reference time "
        f"{r['vpt']['t_ref_bjd_tdb']:.4f} BJD_TDB, depth {r['vpt']['depth_mmag']:.1f} mmag "
        f"(= {pct(r['vpt']['depth_frac'])}), duration {r['vpt']['duration_d'] * 24:.2f} h, "
        f"num_in_transit = {r['vpt']['num_in_transit']}."
    )
    w(
        f"- Errors inflated by √(reduced χ²): G ×{b['G']['err_inflation']:.2f}, "
        f"BP ×{b['BP']['err_inflation']:.2f}, RP ×{b['RP']['err_inflation']:.2f}, "
        f"TESS ×{b['TESS']['err_inflation']:.2f}. Probability mass on the edges of the fine "
        f"grid: {e['edge_mass_fine_grid']:.1e}."
    )
    w("")
    w(
        f"**Alias check.** Profile χ²(P) (minimised over T0, inflated errors) over "
        f"P = {e['grid']['P_range'][0]:.6f} … {e['grid']['P_range'][1]:.6f} d "
        f"(±{N_SIGMA_GRID:.0f} σ of the TESS period). Local minima with Δχ² < {DCHI2_ALIAS:.0f}:"
    )
    w("")
    w("| P (d) | (P − P_TESS) / σ_TESS | T0 (BJD_TDB) | Δχ² | On grid edge |")
    w("| --- | --- | --- | --- | --- |")
    for m in sorted(e["minima"], key=lambda m: m["dchi2"]):
        w(
            f"| {m['P']:.7f} | {m['dP_sigma_tess']:+.1f} | {m['T0']:.4f} | {m['dchi2']:.1f} | "
            f"{'yes' if m['edge'] else 'no'} |"
        )
    w("")
    n_alt = sum(1 for m in e["minima"] if m["dchi2"] > 0)
    sc = r["sensitivity_clean"]
    n_alt_c = sum(1 for m in sc["ephemeris"]["minima"] if m["dchi2"] > 0)
    w(
        "A single minimum: the joint ephemeris is unambiguous within the searched range."
        if n_alt == 0
        else f"{n_alt} secondary minim{'um' if n_alt == 1 else 'a'} within Δχ² < {DCHI2_ALIAS:.0f} "
        "(see the table); the quoted uncertainties describe the main minimum only. "
        + (
            f"With the cleaned Gaia epochs (section 'Sensitivity') {n_alt_c} secondary minima "
            "remain, so the secondary minimum is driven by the removed epochs."
            if n_alt_c == 0
            else f"With the cleaned Gaia epochs, {n_alt_c} secondary minim"
            f"{'um' if n_alt_c == 1 else 'a'} remain."
        )
    )
    w("")
    preds = r["predictions"]
    sig_min = [float(p["mid_sigma_min"]) for p in preds]
    w(
        f"**Predicted transits** {PRED_START[:10]} to {PRED_END[:10]}: {len(preds)} transits, "
        f"1σ mid-time uncertainty {min(sig_min):.1f} to {max(sig_min):.1f} min "
        "(`reports/gaia_epochs_TIC388560514_ephemeris.csv`; epochs counted from the TESS T0 "
        f"{fit['t0'][0]:.5f}; UTC at the geocentre, "
        "BJD_TDB; ingress/egress from T14 only, without the timing uncertainty)."
    )
    w("")
    w("## (c) Gaia vs TESS depth")
    w("")
    w(
        "Expected central depth (instantaneous) from the TESS fit (Rp/R*, b) and the limb "
        f"darkening of each band; 16–84% range from Rp/R* and b drawn independently (the fit's "
        f"correlations were not stored). Metallicity sensitivity: same with Z = {z_alt:+.1f}."
    )
    w("")
    w(
        "| Band | Expected central depth (Z = 0) | 16–84% | Z = "
        f"{z_alt:+.1f} | Measured central depth |"
    )
    w("| --- | --- | --- | --- | --- |")
    for band in ("G", "BP", "RP", "TESS"):
        x0 = ex[band]["0.0"]
        xa = ex[band].get(str(float(z_alt)), x0)
        c, sc = dep["central_measured"][band]
        w(
            f"| {band} | {pct(x0['central'])} | {pct(x0['central_p16_p84'][0])} – "
            f"{pct(x0['central_p16_p84'][1])} | {pct(xa['central'])} | {pct(c)} ± {pct(sc)} |"
        )
    w("")
    w(
        f"TESS central depth after 30-min integration: "
        f"{pct(ex['TESS']['0.0']['central_smeared_30min'])}. The TESS fit's Rp²/R*² = "
        f"{pct(fit['depth_fit'][0])} is a ratio of areas, not an observed depth."
    )
    w("")
    w(
        f"- **Ratio of depth scales k_G / k_TESS = {dep['ratio_G_TESS']:.3f} ± "
        f"{dep['ratio_err']:.3f}** ({(dep['ratio_G_TESS'] - 1) / dep['ratio_err']:+.1f} σ from 1). "
        "Limb darkening is already included in k, so the expected value for the same planet "
        "seen by both instruments, without dilution, is 1."
    )
    w(
        f"- Extra dilution of the TESS light curve needed to reconcile them: "
        f"1 − k_TESS/k_G = **{pct(dep['extra_dilution'], 1)} ± {pct(dep['extra_dilution_err'], 1)}"
        "** of the flux in the TESS aperture coming from other stars (and not corrected)."
    )
    w(
        f"- If so, Rp scales by √(k_G/k_TESS): **Rp = {dep['Rp_rjup_corrected']:.2f} ± "
        f"{dep['Rp_rjup_corrected_err']:.2f} R_J** instead of {dep['Rp_rjup_tess']:.2f} R_J "
        "(b fixed; a full refit with dilution would also free b)."
    )
    w("")
    w("**Diagnostics on the TESS side.**")
    w("")
    w("| QLP flux | Depth scale k (same template, joint ephemeris) | Points |")
    w("| --- | --- | --- |")
    names = {
        "KSPSAP_FLUX_SML": "small aperture (KSPSAP_FLUX_SML)",
        "KSPSAP_FLUX": "best aperture (KSPSAP_FLUX)",
        "KSPSAP_FLUX_LAG": "large aperture (KSPSAP_FLUX_LAG)",
        "SAP_FLUX": "best aperture, not KSP-detrended (SAP_FLUX, biweight here)",
    }
    for col, x in r["apertures"].items():
        w(f"| {names[col]} | {x['k']:.3f} ± {x['k_err']:.3f} | {x['n']} |")
    w("")
    ap = r["apertures"]
    d_sl = ap["KSPSAP_FLUX_SML"]["k"] - ap["KSPSAP_FLUX_LAG"]["k"]
    s_sl = math.hypot(ap["KSPSAP_FLUX_SML"]["k_err"], ap["KSPSAP_FLUX_LAG"]["k_err"])
    w(
        f"Small − large aperture: {d_sl:+.3f} ± {s_sl:.3f} ({d_sl / s_sl:+.1f} σ; the errors are "
        "not independent, since the apertures share pixels). Dilution by stars spread around the "
        "target would make the depth grow as the aperture shrinks; "
        + (
            "that is what is seen."
            if d_sl / s_sl > 2
            else "this is not seen: the depth is "
            + ("smaller" if d_sl < 0 else "larger")
            + " in the small aperture, but the difference is not significant (< 2 σ)."
            if abs(d_sl / s_sl) < 2
            else "**the opposite is seen: the depth is significantly larger in the large aperture**, "
            "which points to background subtraction or a signal partly outside the small "
            "aperture rather than simple dilution."
        )
    )
    w("")
    for s, h in r["qlp_headers"].items():
        w(
            f"- QLP sector {s} header: BESTAP = {h['BESTAP']}, SMALLAP = {h['SMALLAP']}, "
            f"LARGEAP = {h['LARGEAP']}, CALIB = {h['CALIB']}; dilution keywords "
            f"(CROWDSAP, FLFRCSAP, DILUTION, CONTAM*): "
            f"{', '.join(h['dilution_keywords']) or 'none'}."
        )
    w(
        "- QLP dilution correction: nothing in the headers. QLP does not measure the "
        "contamination: it adds the expected flux of the TIC sources and scales each light curve "
        "to the TIC magnitude of the target, and light outside the aperture can make amplitudes "
        "too small (Huang et al. 2020, RNAAS 4, 204). TIC `contratio`: not in the local cache "
        "(the cached TIC cone has only ID, positions, Tmag, GAIAmag)."
    )
    nb = r["neighbours"]
    need = dep["extra_dilution"] / max(1 - dep["extra_dilution"], 1e-9)
    if nb:
        w(
            f"- Gaia DR4 neighbours (cone of {nb['radius_arcsec']:.0f}″, `{nb['file']}`), "
            "G-band flux relative to the target (a proxy for the TESS band): "
            + "; ".join(
                f"within {n * TESS_PIX_ARCSEC:.0f}″ ({n} TESS px): {nb[f'n_{n}px']} stars, "
                f"{pct(nb[f'ratio_{n}px'], 1)}"
                for n in (1, 2, 3)
            )
            + f". Closest neighbour: {nb['closest_sep']:.1f}″, ΔG = {nb['closest_dg']:+.2f}."
        )
        w(f"- Contaminating flux needed, relative to the target: {pct(need, 1)}.")
    w("")
    sc = r["sensitivity_clean"]
    w("## Sensitivity: cleaned Gaia epochs")
    w("")
    w(
        f"Same analysis after removing Gaia epochs whose `transit_acq_flags` has bit {FLAG_BIT} "
        "set (in G these are the only two deep out-of-transit points; the meaning of the bit "
        "was not checked) and brightenings more than 5 robust σ above the median (a transit "
        "never makes the star brighter). Removed: "
        + "; ".join(
            f"{band} {v['flag_bit']} flagged + {v['bright_5sigma']} bright"
            for band, v in sc["removed"].items()
        )
        + "."
    )
    w("")
    w(
        "Relative flux of the G epochs with that bit, and of BP/RP in the same field-of-view "
        "transit: "
        + "; ".join(
            f"Δt = {x['dt_h']:+.2f} h: G {x['G']:.4f}, BP "
            + (f"{x['BP']:.4f}" if x["BP"] is not None else "n/a")
            + ", RP "
            + (f"{x['RP']:.4f}" if x["RP"] is not None else "n/a")
            for x in r["flagged_epochs"]
        )
        + "."
    )
    w("")
    w("| | All epochs | Cleaned |")
    w("| --- | --- | --- |")
    w(
        f"| P (d) | {e['P']:.7f} ± {e['P_err']:.7f} | {sc['ephemeris']['P']:.7f} ± "
        f"{sc['ephemeris']['P_err']:.7f} |"
    )
    w(
        f"| T0 (BJD_TDB) | {e['T0']:.5f} ± {e['T0_err']:.5f} | {sc['ephemeris']['T0']:.5f} ± "
        f"{sc['ephemeris']['T0_err']:.5f} |"
    )
    w(
        f"| Minima with Δχ² < {DCHI2_ALIAS:.0f} (Δχ²) | "
        + ", ".join(f"{m['dchi2']:.1f}" for m in sorted(e["minima"], key=lambda m: m["dchi2"]))
        + " | "
        + ", ".join(
            f"{m['dchi2']:.1f}" for m in sorted(sc["ephemeris"]["minima"], key=lambda m: m["dchi2"])
        )
        + " |"
    )
    for band in ("G", "BP", "RP"):
        a_, c_ = b[band], sc["bands"][band]
        w(
            f"| {band}: epochs / error inflation | {a_['n']} / ×{a_['err_inflation']:.2f} | "
            f"{c_['n']} / ×{c_['err_inflation']:.2f} |"
        )
        w(
            f"| {band}: depth scale k | {a_['k']:.3f} ± {a_['k_err']:.3f} | "
            f"{c_['k']:.3f} ± {c_['k_err']:.3f} |"
        )
        w(
            f"| {band}: model-free depth | {pct(a_['depth'])} ± {pct(a_['sigma'])} | "
            f"{pct(c_['depth'])} ± {pct(c_['sigma'])} |"
        )
    w(
        f"| k_G / k_TESS | {dep['ratio_G_TESS']:.3f} ± {dep['ratio_err']:.3f} | "
        f"{sc['depth']['ratio_G_TESS']:.3f} ± {sc['depth']['ratio_err']:.3f} |"
    )
    w(f"| BP vs RP (σ) | {dep['chroma_k_sigma']:+.1f} | {sc['depth']['chroma_k_sigma']:+.1f} |")
    w("")
    w("## Conclusion")
    w("")
    sig_r = (dep["ratio_G_TESS"] - 1) / dep["ratio_err"]
    det = [x for x in ("G", "BP", "RP") if b[x]["dchi2_transit"] >= 25]
    det_c = [x for x in ("G", "BP", "RP") if sc["bands"][x]["dchi2_transit"] >= 25]
    w(
        "1. Gaia sees the transit on the target itself at the TESS period (the closest Gaia "
        f"neighbour is {r['neighbours'].get('closest_sep', float('nan')):.1f}″ away and "
        f"{r['neighbours'].get('closest_dg', float('nan')):.1f} mag fainter in G). "
        "Δχ² of the transit vs no transit (inflated errors), all epochs: "
        + ", ".join(f"{x} {b[x]['dchi2_transit']:.0f}" for x in ("G", "BP", "RP"))
        + "; cleaned epochs: "
        + ", ".join(f"{x} {sc['bands'][x]['dchi2_transit']:.0f}" for x in ("G", "BP", "RP"))
        + f". Bands with Δχ² ≥ 25 (5σ): {', '.join(det) or 'none'} (all epochs), "
        f"{', '.join(det_c) or 'none'} (cleaned). The depths are "
        + (
            "consistent between BP and RP"
            if abs(dep["chroma_k_sigma"]) < 3 and abs(sc["depth"]["chroma_k_sigma"]) < 3
            else "**different between BP and RP**"
        )
        + f" ({dep['chroma_k_sigma']:+.1f} σ all epochs, {sc['depth']['chroma_k_sigma']:+.1f} σ "
        "cleaned), i.e. no sign of a colour-dependent (blended eclipsing binary) signal."
    )
    w(
        f"2. The joint ephemeris is P = {e['P']:.7f} ± {e['P_err']:.7f} d; "
        + (
            "no competing alias within ±20 σ of the TESS period."
            if n_alt == 0
            else f"{n_alt} weaker minim{'um' if n_alt == 1 else 'a'} (Δχ² ≥ "
            f"{min(m['dchi2'] for m in e['minima'] if m['dchi2'] > 0):.0f}) listed above"
            + (", absent with the cleaned epochs." if n_alt_c == 0 else ".")
        )
        + f" Transits in 2027 are predicted to ±{max(sig_min):.0f} min (1σ) or better."
    )
    if abs(sig_r) < 2:
        w(
            f"3. The Gaia and TESS depths agree within the errors (k_G/k_TESS = "
            f"{dep['ratio_G_TESS']:.2f} ± {dep['ratio_err']:.2f}, {sig_r:+.1f} σ): once limb "
            "darkening, the 30-min TESS integration and the TESS transit shape are accounted "
            "for, there is no significant depth mismatch."
        )
    else:
        w(
            f"3. The Gaia depth is larger than the TESS one: k_G/k_TESS = "
            f"{dep['ratio_G_TESS']:.2f} ± {dep['ratio_err']:.2f} ({sig_r:+.1f} σ). Limb darkening "
            "and the TESS integration time are already in the model, so they do not explain it. "
            f"Uncorrected dilution of about {pct(dep['extra_dilution'], 0)} of the TESS flux would; "
            f"the planet radius would then be {dep['Rp_rjup_corrected']:.2f} ± "
            f"{dep['Rp_rjup_corrected_err']:.2f} R_J. The cleaned Gaia epochs give "
            f"{sc['depth']['ratio_G_TESS']:.2f} ± {sc['depth']['ratio_err']:.2f}. "
            f"For: the known Gaia neighbours within 1 TESS pixel add "
            f"{pct(nb.get('ratio_1px', float('nan')), 0)} of the target's G flux, comparable to "
            f"the {pct(need, 0)} needed (more within 2 pixels), and QLP scales its light curves "
            f"with TIC magnitudes instead of measuring the contamination (Huang et al. 2020). "
            + (
                "Also for: the QLP depth increases as the aperture shrinks"
                if d_sl / s_sl > 2
                else "Against: the QLP depth does not increase as the aperture shrinks"
            )
            + f" (small − large: {d_sl:+.2f} ± {s_sl:.2f}). "
            "Not excluded either: a Gaia depth biased high by the detection (point 4). "
            f"**Conclusion: the mismatch is significant ({sig_r:.1f}σ all epochs, "
            f"{(sc['depth']['ratio_G_TESS'] - 1) / sc['depth']['ratio_err']:.1f}σ cleaned), "
            "is most simply explained by "
            "uncorrected dilution in QLP, and does not argue against a planet on the target; "
            "the planet radius is uncertain between the TESS and the Gaia-scaled values until the "
            "QLP dilution treatment (or a TIC contamination ratio) is checked.**"
        )
    w(
        "4. Caveats: only "
        f"{b['G']['n_in']} G epochs fall in transit, and Gaia found this transit in these same "
        "epochs, so the Gaia depth can be biased high (epochs that happened to scatter low make "
        "the detection easier). The TESS transit shape (b, a/R*) is held fixed; the errors on k "
        "are conditional on it and on the ephemeris. The Gaia per-epoch errors are underestimated "
        f"(reduced χ² out of transit {b['G']['chi2r_oot']:.1f} in G), hence the inflation."
    )
    w("")
    w("![Gaia epoch photometry folded on the joint ephemeris](gaia_epochs_TIC388560514.png)")
    w("")
    (OUT / f"{STEM}.md").write_text("\n".join(L))


if __name__ == "__main__":
    main()
