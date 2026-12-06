"""Reverse study 3: are the transits predicted by the Gaia orbits present in TESS?

Direct test on the short-period ASOI candidates (TESS then covers several orbits) whose transit
probability (rev1) is notable: TESS light curves (SPOC, QLP, TESS-SPOC), BLS search around the
Gaia period (± 3 σ_P, at least ± 0.2 %), expected duration ×{0.5; 1; 2}.
For each star: depth and significance of the best dip, phase relative to the predicted
conjunction (two orientations of ω), and expected depth for a ~1 RJ companion.

Summary: expected transits (Σ P_transit) versus transits found at the right period.
Output: reports/reverse_tess_check.csv.
"""

from __future__ import annotations

import csv
import math
import sys

import numpy as np
from astropy.timeseries import BoxLeastSquares
from common import CTX

from exohunter.ingest.catalogs import TicClient
from exohunter.pipeline import prepare, tess_data
from exohunter.registry.crossmatch import separation_arcsec
from exohunter.vetting import Thresholds

IN = CTX.root / "reports/reverse_tess_coverage.csv"
OUT = CTX.root / "reports/reverse_tess_check.csv"
SNR_MIN = 10.0  # dip kept above this (BLS on TESS curves: correlated noise, cautious threshold)


def tic_of(ra: float, dec: float, gmag: float) -> int | None:
    t, _ = TicClient(CTX.cache).cone(ra, dec, 5.0)
    if len(t) == 0:
        return None
    # nearest star whose Tmag is compatible with G (Tmag ≈ G − 0.5 to G − 1.5)
    d = np.array(
        [
            separation_arcsec(ra, dec, float(a), float(b))
            for a, b in zip(t["ra"], t["dec"], strict=True)
        ]
    )
    tm = np.asarray(t["Tmag"], float)
    ok = np.abs(tm - (gmag - 0.8)) < 1.5
    idx = np.nonzero(ok)[0] if ok.any() else np.arange(len(t))
    return int(t["ID"][idx[np.argmin(d[idx])]])


def check(r: dict[str, str]) -> dict[str, object]:
    out: dict[str, object] = {"candidate": r["candidate"], "tic": None, "n_points": 0}
    tic = tic_of(float(r["ra"]), float(r["dec"]), float(r["g_mag"]))
    out["tic"] = tic
    if tic is None:
        out["status"] = "no TIC"
        return out
    try:
        lcs, _ = tess_data(CTX, tic, with_tpf=False)
    except Exception as exc:
        out["status"] = f"error ({type(exc).__name__})"
        return out
    if not lcs:
        out["status"] = "no TESS light curve"
        return out
    per, s_p = float(r["period"]), float(r["sigma_p_d"])
    dur = max(float(r["duration_h"]) / 24, 0.03)
    p = prepare(lcs, None, Thresholds(CTX.thresholds, "detect"))
    t, f = np.asarray(p.time, float), np.asarray(p.flux, float)
    good = np.isfinite(t) & np.isfinite(f)
    t, f = t[good], f[good]
    out["n_points"] = len(t)
    if len(t) < 500:
        out["status"] = "too few points"
        return out
    span = t.max() - t.min()
    out["n_orbits_span"] = span / per
    half = max(3 * s_p, 0.002 * per)
    periods = np.linspace(per - half, per + half, 400) if half > 0 else np.array([per])
    sig = 1.4826 * np.median(np.abs(f - np.median(f)))
    bls = BoxLeastSquares(t, f, dy=np.full_like(f, sig))
    res = bls.power(periods, [dur * 0.5, dur, min(dur * 2, 0.4 * periods.min())], objective="snr")
    k = int(np.argmax(res.depth_snr))
    p_best, t0, depth, snr = (
        float(res.period[k]),
        float(res.transit_time[k]),
        float(res.depth[k]),
        float(res.depth_snr[k]),
    )
    phases = []
    for key in ("t_conj_bjd", "t_conj_alt_bjd"):
        d = ((t0 - float(r[key])) / p_best + 0.5) % 1.0 - 0.5
        phases.append(abs(d))
    out |= {
        "status": "ok",
        "bls_period": p_best,
        "bls_depth": depth,
        "bls_snr": snr,
        "phase_offset": min(phases),
        "depth_expected": float(r["depth"]),
        "noise_per_transit": sig / math.sqrt(max(dur / np.median(np.diff(t)), 1)),
        "found": snr > SNR_MIN and depth > 0,
    }
    return out


def main(p_max: float, ptr_min: float) -> None:
    rows = [
        r
        for r in csv.DictReader(IN.open())
        if float(r["period"]) < p_max and float(r["p_transit"]) >= ptr_min
    ]
    print(f"candidates P < {p_max} d, P(transit) ≥ {ptr_min}: {len(rows)}", flush=True)
    out = []
    for r in sorted(rows, key=lambda r: -float(r["p_transit"])):
        c = check(r)
        c |= {
            k: r[k]
            for k in (
                "period",
                "p_transit",
                "m2_mj",
                "g_mag",
                "inclination",
                "inclination_error",
                "solution_type",
                "toi",
            )
        }
        out.append(c)
        print(
            f"  {c['candidate']} TIC {c['tic']} P={float(r['period']):.2f} d i={float(r['inclination']):.1f}"
            f"±{float(r['inclination_error']):.1f} m2={float(r['m2_mj']):.0f} MJ P_tr={float(r['p_transit']):.2f} "
            + (
                f"| BLS P={c['bls_period']:.3f} depth={c['bls_depth'] * 1e6:.0f} ppm SNR={c['bls_snr']:.1f} "
                f"Δphase={c['phase_offset']:.2f} (expected {float(r['depth']) * 1e6:.0f} ppm, "
                f"noise/transit {c['noise_per_transit'] * 1e6:.0f} ppm)"
                if c["status"] == "ok"
                else f"| {c['status']}"
            ),
            flush=True,
        )
    keys = sorted(
        {k for c in out for k in c}, key=lambda k: list(out[0]).index(k) if k in out[0] else 99
    )
    with OUT.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        w.writerows(out)
    ok = [c for c in out if c["status"] == "ok"]
    exp = sum(float(c["p_transit"]) for c in ok)  # type: ignore[arg-type]
    found = [c for c in ok if c["found"]]
    print(f"\nwritten: {OUT.relative_to(CTX.root)}")
    print(
        f"checked in TESS: {len(ok)}; expected transits (Σ P_transit): {exp:.1f}; "
        f"significant dips at the Gaia period: {len(found)}"
    )
    for c in found:
        print(
            f"  {c['candidate']} TIC {c['tic']} P={c['bls_period']:.4f} depth={c['bls_depth'] * 1e6:.0f} ppm "  # type: ignore[union-attr]
            f"SNR={c['bls_snr']:.1f} Δphase={c['phase_offset']:.2f} {c['solution_type']} {c['toi']}"
        )


if __name__ == "__main__":
    main(
        float(sys.argv[1]) if len(sys.argv) > 1 else 60.0,
        float(sys.argv[2]) if len(sys.argv) > 2 else 0.05,
    )
