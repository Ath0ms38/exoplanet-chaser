"""Minimal period search on the per-epoch G photometry (phase 0 gate).

This is not module 5: we only check that the ingested series and the
date conversion allow the published period to be recovered.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

import numpy as np
import numpy.typing as npt
from astropy.timeseries import BoxLeastSquares


@dataclass(frozen=True)
class PeriodCheck:
    published_period: float
    best_period: float
    rel_diff: float
    power: float
    depth: float
    duration: float
    t0: float
    n_points: int
    n_in_transit: int


def bls_period_check(
    t_bjd: npt.NDArray[np.float64],
    mag: npt.NDArray[np.float64],
    published_period: float,
    window_frac: float,
    n_periods: int,
    durations_d: Sequence[float],
) -> PeriodCheck:
    """BLS on a window of ± `window_frac` around the published period."""
    if published_period <= 0:
        raise ValueError("Invalid published period")
    ok = np.isfinite(t_bjd) & np.isfinite(mag)
    t, m = t_bjd[ok], mag[ok]
    if len(t) < 10:
        raise ValueError(f"Too few valid epochs ({len(t)})")
    flux = 10.0 ** (-0.4 * (m - np.median(m)))
    p_min = published_period * (1 - window_frac)
    p_max = published_period * (1 + window_frac)
    durations = [d for d in durations_d if d < 0.5 * p_min]
    if not durations:
        raise ValueError("No transit duration compatible with the period")
    periods = np.linspace(p_min, p_max, n_periods)
    bls = BoxLeastSquares(t, flux)
    res = bls.power(periods, durations, objective="likelihood")
    k = int(np.argmax(res.power))
    best, dur, t0 = float(res.period[k]), float(res.duration[k]), float(res.transit_time[k])
    in_transit = bls.transit_mask(t, best, dur, t0)
    return PeriodCheck(
        published_period=published_period,
        best_period=best,
        rel_diff=abs(best - published_period) / published_period,
        power=float(res.power[k]),
        depth=float(res.depth[k]),
        duration=dur,
        t0=t0,
        n_points=len(t),
        n_in_transit=int(np.count_nonzero(in_transit)),
    )
