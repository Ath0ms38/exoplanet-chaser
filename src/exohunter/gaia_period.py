"""Recherche de période minimale sur la photométrie G par époque (porte de la phase 0).

Ce n'est pas le module 5 : on vérifie seulement que les séries ingérées et la
conversion des dates permettent de retrouver la période publiée.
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
    """BLS sur une fenêtre de ± `window_frac` autour de la période publiée."""
    if published_period <= 0:
        raise ValueError("Période publiée invalide")
    ok = np.isfinite(t_bjd) & np.isfinite(mag)
    t, m = t_bjd[ok], mag[ok]
    if len(t) < 10:
        raise ValueError(f"Trop peu d'époques valides ({len(t)})")
    flux = 10.0 ** (-0.4 * (m - np.median(m)))
    p_min = published_period * (1 - window_frac)
    p_max = published_period * (1 + window_frac)
    durations = [d for d in durations_d if d < 0.5 * p_min]
    if not durations:
        raise ValueError("Aucune durée de transit compatible avec la période")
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
