"""TOI-1635.01: TESS checks of the 52 MJ companion suggested by Gaia DR4 astrometry.

1. Which star is eclipsed? (centroid, PSF fit on the difference image, DR4 neighbours)
2. Depth per sector and parity (odd/even) at the ExoFOP period.
3. Secondary eclipse, at all phases (orbit possibly eccentric): a stellar companion
   (≥ 80 MJ, T ≈ 2,800–3,000 K) would produce one of several percent in the TESS band; a
   brown dwarf of ~50 MJ (T ≲ 2,000 K), one barely measurable.
"""

from __future__ import annotations

import math

import numpy as np
from common import CTX, adql

from exohunter.detect.lightcurve import in_transit
from exohunter.detect.search import box_stats
from exohunter.pipeline import Eph, epoch_year, prepare, tess_data
from exohunter.registry.crossmatch import propagate
from exohunter.vet_tess import centroid as cmod
from exohunter.vet_tess import photometric
from exohunter.vetting import Thresholds

TIC, SOURCE_ID = 230086768, 1642301524402771200
PERIOD, T0, DUR_H, DEPTH = 34.9270482759269, 2458736.130762, 2.75469070470889, 0.110265
GAIA_EPOCH = 2017.5


def planck_tess_ratio(t2: float, t1: float) -> float:
    """Surface-brightness ratio in the TESS band (600–1,000 nm), black bodies."""
    lam = np.linspace(600e-9, 1000e-9, 200)
    h, c, k = 6.626e-34, 2.998e8, 1.381e-23

    def b(t: float) -> float:
        return float(np.trapezoid(1 / lam**5 / np.expm1(h * c / (lam * k * t)), lam))

    return b(t2) / b(t1)


def main() -> None:
    th = Thresholds(CTX.thresholds, "vet_tess")
    thd = Thresholds(CTX.thresholds, "detect")
    cone = adql(
        "SELECT source_id, ra, dec, pmra, pmdec, phot_g_mean_mag FROM gaiadr4.gaia_source "
        "WHERE 1 = CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', 246.624072, 66.144224, "
        f"{150 / 3600:.6f}))",
        "study_toi1635_cone",
    )
    tgt = cone[np.asarray(cone["source_id"], dtype=np.int64) == SOURCE_ID][0]
    ra, dec, g = float(tgt["ra"]), float(tgt["dec"]), float(tgt["phot_g_mean_mag"])
    cosd = math.cos(math.radians(dec))
    nbs = [
        (
            (float(n["ra"]) - ra) * cosd * 3600,
            (float(n["dec"]) - dec) * 3600,
            float(n["phot_g_mean_mag"]) - g,
        )
        for n in cone
        if int(n["source_id"]) != SOURCE_ID and np.isfinite(float(n["phot_g_mean_mag"]))
    ]
    print(f"target G = {g:.2f}; DR4 neighbours within 150″: {len(nbs)}")
    for e, n, dg in sorted(nbs, key=lambda x: x[2])[:6]:
        print(f"  neighbour at {math.hypot(e, n):5.1f}″, ΔG = {dg:+.2f}")

    lcs, tpfs = tess_data(CTX, TIC, with_tpf=True)
    print(
        f"\nTESS : {len(lcs)} light curves, {len(tpfs)} pixel files "
        f"(sectors {sorted({lc.sector for lc in lcs})})"
    )
    eph = Eph(PERIOD, T0, DUR_H / 24, DEPTH, "input")
    prep = prepare(lcs, eph, thd)
    t, f = prep.time, prep.flux

    # 1. which star?
    pos = [
        propagate(ra, dec, float(tgt["pmra"]), float(tgt["pmdec"]), GAIA_EPOCH, epoch_year(pf.time))
        for pf in tpfs
    ]
    for res in (
        cmod.centroid_offset(tpfs, pos, PERIOD, T0, eph.duration, th, nbs),
        cmod.source_test(tpfs, pos, PERIOD, T0, eph.duration, DEPTH, th, nbs),
    ):
        vals = ", ".join(f"{v.name}={v.value:.3g}" for v in res.values)
        print(f"\n[{res.test}] {res.verdict} : {vals}")
        if res.extra:
            print(f"   {str(res.extra)[:300]}")

    # 2. depth per eclipse, parity
    n_ep = np.round((t - T0) / PERIOD).astype(int)
    print("\nobserved eclipses (cycle: depth ± error):")
    for k in sorted(set(n_ep[in_transit(t, PERIOD, T0, eph.duration * 0.5)])):
        sel = (n_ep == k) & in_transit(t, PERIOD, T0, eph.duration * 0.5)
        near = (np.abs(t - (T0 + k * PERIOD)) < 1.0) & ~in_transit(
            t, PERIOD, T0, eph.duration * 1.2
        )
        if sel.sum() > 3 and near.sum() > 10:
            d = np.median(f[near]) - np.median(f[sel])
            print(f"  cycle {k:4d}: {d:.4f} ± {np.std(f[near]) / math.sqrt(sel.sum()):.4f}")
    for res in (
        photometric.odd_even(t, f, PERIOD, T0, eph.duration, th, prep.sector),
        photometric.v_shape(t, f, PERIOD, T0, eph.duration, th),
        photometric.secondary_eclipse(t, f, PERIOD, T0, eph.duration, th),
    ):
        vals = ", ".join(f"{v.name}={v.value:.3g}" for v in res.values)
        print(f"[{res.test}] {res.verdict} : {vals}")

    # 3. secondary eclipse at all phases
    out = ~in_transit(t, PERIOD, T0, 2 * eph.duration)
    best = (0.0, 0.0, 0.0, 0.0)
    depths = []
    for ph in np.arange(0.02, 0.98, 0.002):
        for dur in (0.5 * eph.duration, eph.duration, 1.5 * eph.duration):
            d, err, snr, n_in = box_stats(t[out], f[out], PERIOD, T0 + ph * PERIOD, dur)
            if n_in >= 10:
                depths.append((ph, dur, d, err, snr))
                if snr > best[3]:
                    best = (ph, dur, d, snr)
    errs = np.array([x[3] for x in depths if abs(x[1] - eph.duration) < 1e-9])
    print(
        f"\nsecondary eclipse, all phases: max SNR = {best[3]:.1f} at phase {best[0]:.3f} "
        f"(depth {best[2] * 1e6:.0f} ppm); typical depth error "
        f"{np.median(errs) * 1e6:.0f} ppm; phases covered: {len(errs)}"
    )

    k = math.sqrt(DEPTH)  # R₂/R₁ if the eclipse is not grazing (minimum otherwise)
    for label, t2 in (
        ("brown dwarf ~50 MJ, a few Gyr", 1700.0),
        ("young brown dwarf", 2300.0),
        ("star 0.08–0.10 M☉", 2700.0),
        ("star 0.12 M☉", 2900.0),
    ):
        print(
            f"  expected secondary, {label} (T = {t2:.0f} K) : "
            f"{k * k * planck_tess_ratio(t2, 3430.0) * 1e6:,.0f} ppm"
        )


if __name__ == "__main__":
    main()
