"""Recherches de transit : guidée (autour de la période d'entrée et de ses alias), complète (TLS)
et monotransit. Chaque fonction est pure : mêmes entrées, même résultat."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

import numpy as np
from astropy.timeseries import BoxLeastSquares

from exohunter.detect.lightcurve import FloatArray, epoch_index, in_transit

# Fils de calcul de TLS ; réduit dans les processus de calcul parallèle (pipeline.compute_map).
TLS_THREADS: int | None = None


@dataclass(frozen=True)
class Detection:
    method: str
    period: float
    t0: float
    duration: float
    depth: float  # fraction de flux
    depth_err: float
    snr: float
    n_transits: int
    alias_factor: float | None = None
    sde: float | None = None


def noise(flux: FloatArray) -> float:
    """Écart-type robuste (MAD)."""
    return float(1.4826 * np.median(np.abs(flux - np.median(flux))))


def count_transits(time: FloatArray, period: float, t0: float, duration: float) -> int:
    sel = in_transit(time, period, t0, duration)
    return len(np.unique(epoch_index(time[sel], period, t0)))


def box_stats(
    time: FloatArray, flux: FloatArray, period: float, t0: float, duration: float
) -> tuple[float, float, float, int]:
    """Profondeur, erreur, SNR et nombre de points en transit pour une boîte donnée."""
    sel = in_transit(time, period, t0, duration)
    n_in = int(sel.sum())
    if n_in == 0 or (~sel).sum() < 3:
        return float("nan"), float("nan"), 0.0, n_in
    sigma = noise(flux[~sel])
    depth = float(np.median(flux[~sel]) - np.mean(flux[sel]))
    err = sigma / np.sqrt(n_in)
    return depth, float(err), float(depth / err) if err > 0 else 0.0, n_in


def _bls(
    time: FloatArray,
    flux: FloatArray,
    err: FloatArray,
    periods: FloatArray,
    durations: Sequence[float],
) -> tuple[float, float, float]:
    durs = [d for d in durations if d < 0.5 * float(np.min(periods))]
    if not durs:
        durs = [0.25 * float(np.min(periods))]
    bls = BoxLeastSquares(time, flux, err)
    res = bls.power(periods, durs, objective="snr")
    i = int(np.nanargmax(res.power))
    return float(res.period[i]), float(res.transit_time[i]), float(res.duration[i])


def guided_search(
    time: FloatArray,
    flux: FloatArray,
    err: FloatArray,
    period_in: float,
    duration_in: float | None,
    alias_factors: Sequence[float],
    window_frac: float,
    n_periods: int = 4000,
) -> list[Detection]:
    """BLS restreint autour de chaque alias k × P (k dans `alias_factors`)."""
    base = duration_in if duration_in and duration_in > 0 else 0.1
    durations = sorted({base * f for f in (0.5, 0.75, 1.0, 1.5)})
    span = float(np.max(time) - np.min(time))
    out: list[Detection] = []
    for k in alias_factors:
        p = period_in * float(k)
        if p <= 0 or p > span:
            continue
        periods = np.linspace(p * (1 - window_frac), p * (1 + window_frac), n_periods)
        bp, bt0, bdur = _bls(
            time, flux, err, periods, [d * min(1.0, k) ** (1 / 3) for d in durations]
        )
        depth, derr, snr, _ = box_stats(time, flux, bp, bt0, bdur)
        out.append(
            Detection(
                "guided",
                bp,
                bt0,
                bdur,
                depth,
                derr,
                snr,
                count_transits(time, bp, bt0, bdur),
                float(k),
            )
        )
    return out


def best(detections: Sequence[Detection]) -> Detection | None:
    ok = [d for d in detections if np.isfinite(d.snr)]
    return max(ok, key=lambda d: d.snr) if ok else None


def tls_search(
    time: FloatArray,
    flux: FloatArray,
    err: FloatArray,
    period_max: float,
    threads: int | None = None,
) -> Detection:
    """Recherche complète Transit Least Squares (Hippke & Heller 2019), périodes ≤ period_max."""
    import os

    from transitleastsquares import transitleastsquares

    model = transitleastsquares(time, flux, err)
    r = model.power(
        period_max=period_max,
        use_threads=threads or TLS_THREADS or os.cpu_count() or 1,
        show_progress_bar=False,
        verbose=False,
    )
    depth = 1.0 - float(r.depth)
    derr = float(r.depth_mean[1]) if np.ndim(r.depth_mean) else float("nan")
    return Detection(
        "tls",
        float(r.period),
        float(r.T0),
        float(r.duration),
        depth,
        derr,
        float(r.snr),
        int(r.distinct_transit_count),
        None,
        float(r.SDE),
    )


def bls_full_search(
    time: FloatArray,
    flux: FloatArray,
    err: FloatArray,
    p_min: float = 0.5,
    n_periods: int = 20000,
    period_max: float | None = None,
) -> Detection:
    """Variante rapide de la recherche complète (BLS sur une grille en fréquence)."""
    span = float(np.max(time) - np.min(time))
    p_max = max(p_min * 2, min(span / 2, period_max or np.inf))
    freqs = np.linspace(1 / p_max, 1 / p_min, n_periods)
    periods = np.sort(1 / freqs)
    bp, bt0, bdur = _bls(time, flux, err, periods, [0.04, 0.08, 0.12, 0.2])
    depth, derr, snr, _ = box_stats(time, flux, bp, bt0, bdur)
    return Detection("bls", bp, bt0, bdur, depth, derr, snr, count_transits(time, bp, bt0, bdur))


def mono_search(
    time: FloatArray, flux: FloatArray, durations: Sequence[float], step_frac: float = 0.25
) -> Detection:
    """Meilleur événement isolé : boîte glissante, SNR = profondeur / (σ / √n)."""
    sigma = noise(flux)
    med = float(np.median(flux))
    best_d = Detection("mono", float("nan"), float("nan"), float("nan"), 0.0, float("nan"), 0.0, 0)
    order = np.argsort(time)
    t, f = time[order], flux[order]
    csum = np.concatenate([[0.0], np.cumsum(f)])
    for dur in durations:
        step = dur * step_frac
        centres = np.arange(t[0] + dur / 2, t[-1] - dur / 2, step)
        lo = np.searchsorted(t, centres - dur / 2)
        hi = np.searchsorted(t, centres + dur / 2)
        n = hi - lo
        ok = n >= 3
        if not ok.any():
            continue
        mean = np.where(ok, (csum[hi] - csum[lo]) / np.maximum(n, 1), med)
        depth = med - mean
        snr = np.where(ok, depth / (sigma / np.sqrt(np.maximum(n, 1))), 0.0)
        i = int(np.argmax(snr))
        if snr[i] > best_d.snr:
            best_d = Detection(
                "mono",
                float("nan"),
                float(centres[i]),
                float(dur),
                float(depth[i]),
                float(sigma / np.sqrt(n[i])),
                float(snr[i]),
                1,
            )
    return best_d
