"""Préparation des courbes TESS : assemblage des secteurs, masque du transit, détendançage."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

import numpy as np
import numpy.typing as npt

from exohunter.ingest.tess import LightCurve

FloatArray = npt.NDArray[np.float64]


@dataclass(frozen=True)
class Prepared:
    time: FloatArray  # BJD_TDB
    flux: FloatArray  # détendancé (1 hors transit)
    flux_err: FloatArray
    raw: FloatArray  # flux normalisé avant détendançage
    trend: FloatArray
    sector: npt.NDArray[np.int64]
    exptime_d: float
    window_d: float
    sha256: tuple[str, ...]


def phase(time: FloatArray, period: float, t0: float) -> FloatArray:
    """Phase centrée sur le transit, dans [-0,5 ; 0,5[."""
    return np.asarray(((time - t0) / period + 0.5) % 1.0 - 0.5, dtype=np.float64)


def in_transit(
    time: FloatArray, period: float, t0: float, duration: float
) -> npt.NDArray[np.bool_]:
    return np.abs(phase(time, period, t0) * period) < 0.5 * duration


def epoch_index(time: FloatArray, period: float, t0: float) -> npt.NDArray[np.int64]:
    return np.asarray(np.round((time - t0) / period), dtype=np.int64)


def stitch(
    lcs: Sequence[LightCurve],
) -> tuple[FloatArray, FloatArray, FloatArray, npt.NDArray[np.int64]]:
    if not lcs:
        raise ValueError("Aucune courbe de lumière")
    t = np.concatenate([lc.time for lc in lcs])
    f = np.concatenate([lc.flux for lc in lcs])
    e = np.concatenate([lc.flux_err for lc in lcs])
    s = np.concatenate([np.full(len(lc.time), lc.sector, dtype=np.int64) for lc in lcs])
    order = np.argsort(t)
    return t[order], f[order], e[order], s[order]


def biweight_trend(time: FloatArray, flux: FloatArray, window: float) -> FloatArray:
    """Tendance biweight (wotan) ; NaN aux points exclus, interpolée ensuite."""
    from wotan import flatten

    _, trend = flatten(
        time, flux, method="biweight", window_length=window, return_trend=True, break_tolerance=0.5
    )
    return np.asarray(trend, dtype=np.float64)


def detrend(
    lcs: Sequence[LightCurve],
    window_d: float,
    mask: npt.NDArray[np.bool_] | None = None,
) -> Prepared:
    """Détendançage biweight ; les points de `mask` (transits connus) n'influencent pas la tendance."""
    t, f, e, s = stitch(lcs)
    use = np.ones(len(t), dtype=bool) if mask is None else ~mask
    trend = np.full(len(t), np.nan)
    for sec in np.unique(s):
        sel = s == sec
        fit = sel & use
        if fit.sum() < 10:
            continue
        tr = biweight_trend(t[fit], f[fit], window_d)
        ok = np.isfinite(tr)
        if ok.sum() < 2:
            continue
        trend[sel] = np.interp(t[sel], t[fit][ok], tr[ok])
    good = np.isfinite(trend) & (trend > 0)
    exptime = float(np.median([lc.exptime_d for lc in lcs]))
    return Prepared(
        t[good],
        f[good] / trend[good],
        e[good] / trend[good],
        f[good],
        trend[good],
        s[good],
        exptime,
        window_d,
        tuple(sorted(lc.sha256 for lc in lcs)),
    )


def window_length(duration_d: float, min_window_d: float, factor: float) -> float:
    """Fenêtre biweight : au moins `factor` × la durée attendue (spécification, module 3)."""
    return float(max(min_window_d, factor * duration_d))
