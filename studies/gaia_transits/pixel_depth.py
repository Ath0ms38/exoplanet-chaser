"""Transit depth measured directly in the TESS pixels, free of light from neighbouring stars.

Why: the Gaia transit of TIC 388560514 is ~1.35 times deeper than the QLP light curve. QLP does
not measure contamination: it scales its aperture flux to the TIC magnitude of the target
(Huang et al. 2020, RNAAS 4, 204, section 2, step 7), and its own caveats note that light of the
target falling outside the aperture makes the depth too shallow. Here the TESScut images are
modelled star by star instead.

Method, per sector (TESScut full-frame cut-outs, quality = 0):
1. stacked images: mean "in transit" image (|Δt| < 0.3 T14) and mean "out of transit" image
   (0.75 T14 < |Δt| < 2 T14), using only transits covered on both sides;
2. every Gaia DR4 star of the field becomes a Gaussian spot at its position (proper motion
   applied); its TESS-band flux relative to the target comes from G and BP − RP
   (Stassun et al. 2019, TIC v8 relation). The out-of-transit image is fitted with
   background + F_target × spot(target) + s × Σ r_i spot(i) (variant "grouped"), or with the
   bright neighbours given free fluxes (variant "free neighbours"). The spot width is the one
   that fits the out-of-transit image best;
3. the difference image (out − in) is fitted with background + A × spot(target);
4. pixel depth = A / F_target: the fraction of the target's own light lost in transit.
It also gives the depth one would read in circular apertures of growing radius (curve of
growth), with and without QLP-style scaling to the target flux.

The same window definitions are applied to the light curves (QLP for TIC 388560514; SPOC PDCSAP,
which is corrected for crowding and for the flux outside the aperture, for the validation star
HAT-P-25), so the depths are directly comparable.

Output: reports/pixel_depth_TIC388560514.json and .md
Usage: python pixel_depth.py   (network needed once, to fetch the HAT-P-25 cut-outs)
"""

from __future__ import annotations

import json
import sys
from dataclasses import dataclass
from pathlib import Path

import duckdb
import numpy as np
from astropy.coordinates import SkyCoord
from astropy.io import fits
from astropy.table import Table

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "transit_astrometry"))
from common import CTX, adql

from exohunter.ingest.tess import PixelFile, read_cutout
from exohunter.pipeline import epoch_year, tess_client
from exohunter.registry.crossmatch import propagate

ROOT = Path(__file__).resolve().parents[2]
OUT_JSON = ROOT / "reports" / "pixel_depth_TIC388560514.json"
OUT_MD = ROOT / "reports" / "pixel_depth_TIC388560514.md"
CUTOUT_PX = 13
CONE_ARCSEC = 260.0  # covers the 13 × 13 px cut-out (21″/px) and stars just outside it
DMAG_MAX = 7.0  # Gaia stars up to 7 mag fainter than the target are modelled
FREE_DMAG = 2.5  # "free neighbours" variant: free flux if ΔT < 2.5 and within 3.5 px
FREE_RADIUS_PX = 3.5
SIGMA_GRID = np.arange(0.50, 2.01, 0.025)
APERTURE_RADII = (1.0, 1.5, 1.75, 2.0, 2.5, 3.0, 3.5, 4.0)
IN_FRAC, OUT_LO, OUT_HI = 0.3, 0.75, 2.0  # windows in units of T14
TESS_ZP = 15000.0  # e−/s for T = 10 (TESS Instrument Handbook), only for a sanity check


@dataclass
class Target:
    name: str
    tic: int
    gaia_id: int | None  # None: brightest Gaia star within 5″ of (ra, dec)
    ra: float
    dec: float
    sectors: tuple[int, ...]
    period: float
    t0: float
    t14: float
    lc_files: dict[str, list[Path]]  # label → light curves (same windows as the pixels)


def tmag(g: np.ndarray, bprp: np.ndarray) -> np.ndarray:
    """TESS magnitude from Gaia G and BP − RP (Stassun et al. 2019, eq. 1); G − 0.43 without colour."""
    c = np.asarray(bprp, dtype=float)
    t = g - 0.00522555 * c**3 + 0.0891337 * c**2 - 0.633923 * c + 0.0324473
    return np.where(np.isfinite(c) & (c > -0.2) & (c < 3.0), t, g - 0.430)


def gaia_field(tg: Target) -> tuple[Table, int]:
    q = (
        "SELECT source_id, ra, dec, pmra, pmdec, phot_g_mean_mag, bp_rp FROM gaiadr4.gaia_source "
        f"WHERE 1 = CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {tg.ra}, {tg.dec}, "
        f"{CONE_ARCSEC / 3600})) AND phot_g_mean_mag IS NOT NULL"
    )
    t = adql(q, f"pixel_depth_cone_{tg.tic}")
    if tg.gaia_id is not None:
        idx = int(np.flatnonzero(np.asarray(t["source_id"]) == tg.gaia_id)[0])
    else:
        sep = SkyCoord(t["ra"], t["dec"], unit="deg").separation(
            SkyCoord(tg.ra, tg.dec, unit="deg")
        )
        near = np.flatnonzero(sep.arcsec < 5.0)
        idx = int(near[np.argmin(np.asarray(t["phot_g_mean_mag"])[near])])
    return t, idx


def gauss(shape: tuple[int, int], x0: float, y0: float, s: float) -> np.ndarray:
    yy, xx = np.mgrid[0 : shape[0], 0 : shape[1]]
    return np.exp(-((xx - x0) ** 2 + (yy - y0) ** 2) / (2 * s * s)) / (2 * np.pi * s * s)


def lsq(
    cols: list[np.ndarray], data: np.ndarray, w: np.ndarray
) -> tuple[np.ndarray, np.ndarray, float]:
    ok = np.isfinite(data) & np.isfinite(w) & (w > 0)
    a = np.stack([np.ones(ok.sum()), *[c[ok] for c in cols]], axis=1) * w[ok][:, None]
    b = data[ok] * w[ok]
    coef, *_ = np.linalg.lstsq(a, b, rcond=None)
    r = b - a @ coef
    cov = np.linalg.pinv(a.T @ a) * max(float(r @ r) / max(len(b) - a.shape[1], 1), 1.0)
    return coef, np.sqrt(np.clip(np.diag(cov), 0, None)), float(r @ r)


def windows(
    t: np.ndarray, period: float, t0: float, t14: float
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """(in-transit mask, out-of-transit mask, epoch); only epochs covered on both sides."""
    n = np.round((t - t0) / period)
    dt = t - (t0 + n * period)
    intr = np.abs(dt) < IN_FRAC * t14
    out = (np.abs(dt) > OUT_LO * t14) & (np.abs(dt) < OUT_HI * t14)
    good = []
    for e in np.unique(n[intr]):
        m = n == e
        if (
            (intr & m).sum() >= 2
            and (out & m & (dt < 0)).sum() >= 2
            and (out & m & (dt > 0)).sum() >= 2
        ):
            good.append(e)
    keep = np.isin(n, good)
    return intr & keep, out & keep, n


def lc_depth(
    t: np.ndarray, f: np.ndarray, period: float, t0: float, t14: float
) -> dict[str, float]:
    """Depth in the same windows as the pixel analysis: mean over transits of 1 − <in>/<out>."""
    ok = np.isfinite(t) & np.isfinite(f)
    t, f = t[ok], f[ok]
    intr, out, n = windows(t, period, t0, t14)
    d = [1 - np.mean(f[intr & (n == e)]) / np.mean(f[out & (n == e)]) for e in np.unique(n[intr])]
    d = np.asarray(d)
    return {
        "depth": float(np.mean(d)),
        "err": float(np.std(d, ddof=1) / np.sqrt(len(d))) if len(d) > 1 else float("nan"),
        "n_transits": len(d),
    }


def pixel_sector(pf: PixelFile, tg: Target, field: Table, it: int) -> dict[str, object] | None:
    intr, out, n = windows(pf.time, tg.period, tg.t0, tg.t14)
    if intr.sum() < 2:
        return None
    img_out = np.nanmean(pf.flux[out], axis=0)
    img_in = np.nanmean(pf.flux[intr], axis=0)
    diff = img_out - img_in
    # noise of the difference image: scatter of the per-transit difference images
    per = [
        np.nanmean(pf.flux[out & (n == e)], axis=0) - np.nanmean(pf.flux[intr & (n == e)], axis=0)
        for e in np.unique(n[intr])
    ]
    noise = np.nanstd(np.asarray(per), axis=0, ddof=1) / np.sqrt(len(per))
    yr = epoch_year(pf.time)
    g0 = float(CTX.settings.require_float("crossmatch.gaia_epoch"))
    xy = []
    for row in field:
        ra, dec = propagate(
            float(row["ra"]),
            float(row["dec"]),
            float(row["pmra"] or 0),
            float(row["pmdec"] or 0),
            g0,
            yr,
        )
        x, y = pf.wcs.world_to_pixel(SkyCoord(ra, dec, unit="deg"))
        xy.append((float(x), float(y)))
    xy = np.asarray(xy)
    T = tmag(
        np.asarray(field["phot_g_mean_mag"], dtype=float), np.asarray(field["bp_rp"], dtype=float)
    )
    r = 10 ** (-0.4 * (T - T[it]))
    ny, nx = img_out.shape
    inside = (
        (np.arange(len(field)) != it)
        & (T - T[it] <= DMAG_MAX)
        & (xy[:, 0] > -3)
        & (xy[:, 0] < nx + 2)
        & (xy[:, 1] > -3)
        & (xy[:, 1] < ny + 2)
    )
    dist = np.hypot(xy[:, 0] - xy[it, 0], xy[:, 1] - xy[it, 1])
    free = inside & (T - T[it] < FREE_DMAG) & (dist < FREE_RADIUS_PX)
    w_out = 1.0 / np.sqrt(np.clip(img_out, 1.0, None))  # Poisson-like weights

    def out_fit(s: float, variant: str) -> tuple[np.ndarray, np.ndarray, float]:
        pt = gauss(img_out.shape, *xy[it], s).ravel()
        if variant == "grouped":
            grp = sum(r[i] * gauss(img_out.shape, *xy[i], s) for i in np.flatnonzero(inside))
            cols = [pt, np.ravel(grp)]
        else:
            grp = sum(
                r[i] * gauss(img_out.shape, *xy[i], s) for i in np.flatnonzero(inside & ~free)
            )
            cols = [pt, np.ravel(grp)] + [
                gauss(img_out.shape, *xy[i], s).ravel() for i in np.flatnonzero(free)
            ]
        return lsq(cols, img_out.ravel(), w_out.ravel())

    s_best = float(SIGMA_GRID[np.argmin([out_fit(s, "grouped")[2] for s in SIGMA_GRID])])
    res: dict[str, object] = {
        "sector": pf.sector,
        "n_transits": len(per),
        "psf_sigma_px": s_best,
        "target_xy": [float(xy[it, 0]), float(xy[it, 1])],
        "n_stars_modelled": int(inside.sum()) + 1,
        "n_free_neighbours": int(free.sum()),
        "neighbour_flux_ratio_within_1px": float(r[inside & (dist < 1.0)].sum()),
        "neighbour_flux_ratio_within_2p5px": float(r[inside & (dist < 2.5)].sum()),
    }
    w_diff = 1.0 / noise
    variants = {}
    for variant in ("grouped", "free neighbours"):
        for ds in (-0.15, 0.0, 0.15):
            s = s_best + ds
            co, _, _ = out_fit(s, variant)
            ft = float(co[1])
            pt = gauss(img_out.shape, *xy[it], s).ravel()
            cd, ed, _ = lsq([pt], diff.ravel(), w_diff.ravel())
            variants[f"{variant}, sigma{ds:+.2f}"] = {
                "F_target": ft,
                "A": float(cd[1]),
                "depth": float(cd[1]) / ft,
                "depth_err": float(ed[1]) / ft,
                "group_scale": float(co[2]),
            }
    res["variants"] = variants
    best = variants["grouped, sigma+0.00"]
    res["F_target_expected_tmag"] = float(TESS_ZP * 10 ** (-0.4 * (T[it] - 10)))
    # curve of growth (background = constants of the fits)
    co, _, _ = out_fit(s_best, "grouped")
    pt = gauss(img_out.shape, *xy[it], s_best).ravel()
    cd, _, _ = lsq([pt], diff.ravel(), w_diff.ravel())
    yy, xx = np.mgrid[0:ny, 0:nx]
    rr = np.hypot(xx - xy[it, 0], yy - xy[it, 1])
    cog = []
    for rad in APERTURE_RADII:
        ap = (rr < rad) & np.isfinite(diff) & np.isfinite(img_out)
        lost = float(np.sum(diff[ap] - cd[0]))
        tot = float(np.sum(img_out[ap] - co[0]))
        cog.append(
            {
                "radius_px": rad,
                "raw_depth": lost / tot,  # no deblending at all
                "scaled_to_target_flux": lost / best["F_target"],  # QLP-like: aperture loss only
            }
        )
    res["curve_of_growth"] = cog
    return res


def combine(vals: list[tuple[float, float]]) -> tuple[float, float]:
    v = np.asarray(vals)
    w = 1 / v[:, 1] ** 2
    return float((v[:, 0] * w).sum() / w.sum()), float(1 / np.sqrt(w.sum()))


def analyse(tg: Target) -> dict[str, object]:
    field, it = gaia_field(tg)
    client = tess_client(CTX)
    sectors = []
    for s in tg.sectors:
        pf = read_cutout(client.cutout(tg.ra, tg.dec, s, CUTOUT_PX), s)
        if pf is None:
            print(f"  {tg.name} sector {s}: cut-out rejected (CCD edge)")
            continue
        r = pixel_sector(pf, tg, field, it)
        if r is not None:
            sectors.append(r)
            v = r["variants"]["grouped, sigma+0.00"]
            print(
                f"  {tg.name} S{s}: sigma {r['psf_sigma_px']:.2f} px, pixel depth "
                f"{v['depth']:.2%} ± {v['depth_err']:.2%} ({r['n_transits']} transits)"
            )
    lcs = {}
    for label, files in tg.lc_files.items():
        per_sector = []
        for f in files:
            h = fits.open(f)
            d = h[1].data
            col = label.split(":")[-1]
            ok = d["QUALITY"] == 0
            t = np.asarray(d["TIME"][ok], dtype=float) + 2457000.0
            fl = np.asarray(d[col][ok], dtype=float)
            res = lc_depth(t, fl / np.nanmedian(fl), tg.period, tg.t0, tg.t14)
            res["sector"] = int(h[0].header["SECTOR"])
            per_sector.append(res)
        pairs = [(p["depth"], p["err"]) for p in per_sector if np.isfinite(p["err"])]
        lcs[label] = {"per_sector": per_sector, "combined": combine(pairs) if pairs else None}
    summary = {}
    for key in sectors[0]["variants"] if sectors else []:
        summary[key] = combine(
            [(s["variants"][key]["depth"], s["variants"][key]["depth_err"]) for s in sectors]
        )
    return {
        "name": tg.name,
        "tic": tg.tic,
        "gaia_source_id": int(field["source_id"][it]),
        "ephemeris": {"period": tg.period, "t0": tg.t0, "t14": tg.t14},
        "sectors": sectors,
        "pixel_depth": summary,
        "light_curves": lcs,
    }


def hatp25() -> Target:
    files = sorted(
        (ROOT / "data/raw/mast/tess_files").glob("tess*-s00[47]?-0000000035022727-*-s_lc.fits.fits")
    )
    h = fits.open(files[0])[0].header
    t_all, f_all = [], []
    for f in files:
        d = fits.open(f)[1].data
        ok = (d["QUALITY"] == 0) & np.isfinite(d["PDCSAP_FLUX"])
        t_all.append(d["TIME"][ok] + 2457000.0)
        f_all.append(d["PDCSAP_FLUX"][ok] / np.nanmedian(d["PDCSAP_FLUX"][ok]))
    t, f = np.concatenate(t_all), np.concatenate(f_all)
    # ephemeris refined on the SPOC data themselves (literature period as the starting point)
    p0, t14 = 3.652836, 0.1174  # Quinn et al. 2012
    # period and mid-time that minimise the mean flux in the transit core
    best = (np.inf, 0.0, 0.0)
    tref = t[np.argmin(f)]
    for p in p0 + np.linspace(-3e-5, 3e-5, 61):
        for tc in tref + np.linspace(-0.03, 0.03, 121):
            x = (((t - tc) / p + 0.5) % 1 - 0.5) * p
            m = np.abs(x) < 0.4 * t14
            score = float(np.mean(f[m])) if m.any() else np.inf
            if score < best[0]:
                best = (score, p, tc)
    return Target(
        "HAT-P-25",
        35022727,
        None,
        float(h["RA_OBJ"]),
        float(h["DEC_OBJ"]),
        tuple(sorted({int(fits.open(f)[0].header["SECTOR"]) for f in files})),
        best[1],
        best[2],
        t14,
        {"SPOC:PDCSAP_FLUX": files, "SPOC:SAP_FLUX": files},
    )


def candidate() -> Target:
    g = json.loads((ROOT / "reports/gaia_epochs_TIC388560514.json").read_text())
    con = duckdb.connect(str(ROOT / "data/results/exohunter.duckdb"), read_only=True)
    ra, dec, sid = con.execute(
        "select s.ra, s.dec, s.gaia_dr4_id from candidates c join stars s using (star_id) "
        "where c.cand_id = 'EH-000387'"
    ).fetchone()
    t14 = (
        con.execute(
            "select value from metrics_latest where cand_id = 'EH-000387' and module = 'characterize' "
            "and name = 't14'"
        ).fetchone()[0]
        / 24.0
    )
    files = sorted(
        (ROOT / "data/raw/mast/tess_files").glob(
            "hlsp_qlp_tess_ffi_s*-0000000388560514_tess_v01_llc.fits.fits"
        )
    )
    return Target(
        "TIC 388560514",
        388560514,
        int(sid),
        float(ra),
        float(dec),
        (16, 17, 24),
        float(g["ephemeris"]["P"]),
        float(g["ephemeris"]["T0"]),
        float(t14),
        {
            f"QLP:{c}": files
            for c in ("KSPSAP_FLUX_SML", "KSPSAP_FLUX", "KSPSAP_FLUX_LAG", "SAP_FLUX")
        },
    )


def main() -> None:
    out = {}
    for tg in (hatp25(), candidate()):
        print(f"{tg.name}: P = {tg.period:.6f} d, T0 = {tg.t0:.5f}, sectors {tg.sectors}")
        out[tg.name] = analyse(tg)
    OUT_JSON.write_text(json.dumps(out, indent=1, default=float))
    write_markdown(out)
    print(f"written: {OUT_JSON}, {OUT_MD}")


def write_markdown(out: dict[str, dict[str, object]]) -> None:
    L = [
        "# Transit depth measured in the TESS pixels",
        "",
        "All numbers are written by `studies/gaia_transits/pixel_depth.py` (method in its "
        f"docstring); machine-readable version: `{OUT_JSON.name}`. Depths are the mean depth "
        f"in the window |Δt| < {IN_FRAC} T14, measured the same way in the pixels and in the "
        "light curves.",
        "",
    ]
    for name, r in out.items():
        L += [f"## {name}", "", "| Measurement | Depth |", "| --- | --- |"]
        for k, v in r["pixel_depth"].items():
            L.append(f"| pixels, {k} | {v[0]:.2%} ± {v[1]:.2%} |")
        for lab, lc in r["light_curves"].items():
            if lc["combined"]:
                c = lc["combined"]
                L.append(f"| light curve {lab} | {c[0]:.2%} ± {c[1]:.2%} |")
        L.append("")
        for sct in r["sectors"]:
            L.append(
                f"- Sector {sct['sector']}: {sct['n_transits']} transits, spot width "
                f"{sct['psf_sigma_px']:.2f} px, {sct['n_stars_modelled']} stars modelled, "
                f"neighbour flux within 2.5 px = {sct['neighbour_flux_ratio_within_2p5px']:.2f} × "
                "the target."
            )
        L.append("")
    OUT_MD.write_text("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
