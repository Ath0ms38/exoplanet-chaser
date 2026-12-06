"""Does QLP's own detrending make the TESS transit of TIC 388560514 shallower?

QLP's detrended flux (KSPSAP_FLUX) is a spline fit made without knowing where the transits are;
such a fit can follow part of the dip, which makes the transit shallower and leaves a small
"shoulder" above the baseline on each side. This script measures the central transit depth and
the shoulder height for each QLP flux column (detrended large, optimal and small apertures, and
raw SAP_FLUX), each time dividing every transit by a polynomial baseline fitted to its own
out-of-transit points.

Inputs: cached QLP light curves (data/raw/mast/tess_files/), joint Gaia + TESS ephemeris
(reports/gaia_epochs_TIC388560514.json) and the fitted duration T14 (database, read-only).
Output: reports/qlp_depth_check_TIC388560514.csv
Usage: EXOHUNTER_OFFLINE=1 python qlp_depth_check.py
"""

from __future__ import annotations

import csv
import json
from pathlib import Path

import duckdb
import numpy as np
from astropy.io import fits

ROOT = Path(__file__).resolve().parents[2]
TIC = 388560514
CAND = "EH-000387"
OUT = ROOT / "reports" / f"qlp_depth_check_TIC{TIC}.csv"
COLUMNS = ("KSPSAP_FLUX", "KSPSAP_FLUX_LAG", "KSPSAP_FLUX_SML", "SAP_FLUX")
# (half-width of the window around each transit in days, polynomial degree of the baseline)
BASELINES = ((0.30, 1), (0.40, 2), (0.50, 2))
CORE_H = 0.5  # |t - mid-transit| < 0.5 h: "central depth"
SHOULDER_H = (1.4, 2.0)  # just outside the transit (T14/2 ≈ 1.3 h)


def ephemeris() -> tuple[float, float]:
    d = json.loads((ROOT / "reports" / f"gaia_epochs_TIC{TIC}.json").read_text())
    return float(d["ephemeris"]["P"]), float(d["ephemeris"]["T0"])


def t14_days() -> float:
    con = duckdb.connect(str(ROOT / "data/results/exohunter.duckdb"), read_only=True)
    row = con.execute(
        "select value from metrics_latest where cand_id = ? and module = 'characterize' "
        "and test = 'transit_fit' and name = 't14'",
        [CAND],
    ).fetchone()
    assert row is not None, "t14 missing: rerun characterize"
    return float(row[0]) / 24.0


def measure(
    files: list[Path], col: str, period: float, t0: float, t14: float, half: float, deg: int
) -> dict[str, float]:
    xs, ys = [], []
    for f in files:
        d = fits.open(f)[1].data
        t = d["TIME"] + 2457000.0  # BTJD → BJD_TDB
        fl = np.asarray(d[col], dtype=float)
        ok = np.isfinite(t) & np.isfinite(fl) & (d["QUALITY"] == 0)
        t, fl = t[ok], fl[ok]
        n = np.round((t - t0) / period)
        for e in np.unique(n):
            w = (n == e) & (np.abs(t - (t0 + e * period)) < half)
            x = t[w] - (t0 + e * period)
            o = np.abs(x) > 0.75 * t14
            if (x[o] < 0).sum() < 3 or (x[o] > 0).sum() < 3 or (np.abs(x) < 0.5 * t14).sum() < 2:
                continue  # transit not covered on both sides
            c = np.polyfit(x[o], fl[w][o], deg)
            xs.append(x * 24.0)
            ys.append(fl[w] / np.polyval(c, x))
    x, y = np.concatenate(xs), np.concatenate(ys)
    out = np.abs(x) > 0.75 * t14 * 24.0
    sd = 1.4826 * np.median(np.abs(y[out] - np.median(y[out])))
    core = np.abs(x) < CORE_H
    sh = (np.abs(x) > SHOULDER_H[0]) & (np.abs(x) < SHOULDER_H[1])
    return {
        "n_transits": len(xs),
        "central_depth": float(1 - np.mean(y[core])),
        "central_depth_err": float(sd / np.sqrt(core.sum())),
        "shoulder": float(np.mean(y[sh]) - 1),
        "shoulder_err": float(sd / np.sqrt(sh.sum())),
    }


def main() -> None:
    period, t0 = ephemeris()
    t14 = t14_days()
    files = sorted(
        (ROOT / "data/raw/mast/tess_files").glob(
            f"hlsp_qlp_tess_ffi_s*-{TIC:016d}_tess_v01_llc.fits.fits"
        )
    )
    rows = []
    for col in COLUMNS:
        for half, deg in BASELINES:
            r = measure(files, col, period, t0, t14, half, deg)
            rows.append({"flux_column": col, "window_half_d": half, "baseline_degree": deg, **r})
            print(
                f"{col:16s} ±{half} d, degree {deg}: {r['n_transits']} transits, central depth "
                f"{r['central_depth']:.2%} ± {r['central_depth_err']:.2%}, shoulder "
                f"{r['shoulder']:+.2%} ± {r['shoulder_err']:.2%}"
            )
    with OUT.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        for r in rows:
            w.writerow({k: (f"{v:.5f}" if isinstance(v, float) else v) for k, v in r.items()})
    print(f"written: {OUT} ({len(files)} sectors)")


if __name__ == "__main__":
    main()
