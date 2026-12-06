"""Photometric tests: odd/even, secondary eclipse, V shape."""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np
import numpy.typing as npt
from scipy.optimize import least_squares

from exohunter.detect.lightcurve import FloatArray, epoch_index, in_transit, phase
from exohunter.detect.search import box_stats
from exohunter.vetting import TestResult, Thresholds, Value, not_applicable

MODULE = "vet_tess"


def _odd_even_diff(
    time: FloatArray, flux: FloatArray, period: float, t0: float, duration: float
) -> tuple[float, float, float, float, float, float] | None:
    ep = epoch_index(time, period, t0)
    odd, even = ep % 2 == 1, ep % 2 == 0
    if not (
        in_transit(time[odd], period, t0, duration).any()
        and in_transit(time[even], period, t0, duration).any()
    ):
        return None
    d_odd, e_odd, _, _ = box_stats(time[odd], flux[odd], period, t0, duration)
    d_even, e_even, _, _ = box_stats(time[even], flux[even], period, t0, duration)
    if not all(np.isfinite([d_odd, e_odd, d_even, e_even])):
        return None
    return d_odd - d_even, math.hypot(e_odd, e_even), d_odd, e_odd, d_even, e_even


def odd_even(
    time: FloatArray,
    flux: FloatArray,
    period: float,
    t0: float,
    duration: float,
    th: Thresholds,
    sector: npt.NDArray[np.int64] | None = None,
) -> TestResult:
    """Depths of the even and odd transits.

    The difference is computed sector by sector, then combined: the depth varies from one
    sector to another (SPOC, TESS-SPOC, QLP pipelines, different cadences), and mixing the
    sectors creates a false difference (real case TOI-5330, 5 December 2026). The error is
    inflated when the sectors contradict each other more than their noise allows.
    """
    groups = np.zeros(len(time), dtype=np.int64) if sector is None else np.asarray(sector)
    diffs, errs = [], []
    for g in np.unique(groups):
        sel = groups == g
        r = _odd_even_diff(time[sel], flux[sel], period, t0, duration)
        if r is not None and r[1] > 0:
            diffs.append(r[0])
            errs.append(r[1])
    whole = _odd_even_diff(time, flux, period, t0, duration)
    if not diffs or whole is None:
        return not_applicable(
            MODULE, "odd_even", "at least one even and one odd transit are needed"
        )
    d, e = np.asarray(diffs), np.asarray(errs)
    w = 1 / e**2
    mean = float(np.sum(w * d) / np.sum(w))
    err = float(1 / math.sqrt(np.sum(w)))
    if len(d) > 1:
        chi2_red = float(np.sum(w * (d - mean) ** 2) / (len(d) - 1))
        err *= math.sqrt(max(chi2_red, 1.0))
    sig = abs(mean) / err
    _, _, d_odd, e_odd, d_even, e_even = whole
    verdict = "fail" if sig > th.f("odd_even_max_sigma") else "pass"
    return TestResult(
        "odd_even",
        MODULE,
        [
            Value("depth_odd", d_odd, "frac", e_odd, e_odd),
            Value("depth_even", d_even, "frac", e_even, e_even),
            Value("diff_within_sectors", mean, "frac", err, err),
            Value("n_sectors", float(len(d))),
            Value("sigma", sig, "sigma"),
        ],
        verdict,
    )


SCAN_DURATIONS = (0.4, 0.7, 1.0, 1.5)  # × transit duration (eccentric orbit: different duration)


@dataclass(frozen=True)
class SecondaryScan:
    phase: float  # phase (fraction of the period since transit) of the most significant dip
    duration: float  # d
    depth: float
    err: float
    sigma: float  # significance normalised by the scatter of the other phases (correlated noise)
    n_orbits: int  # orbits covering the phase of the dip


def _scan(
    ph: FloatArray, f: FloatArray, med: float, sigma: float, centres: FloatArray, w: float
) -> tuple[FloatArray, FloatArray, FloatArray]:
    """Boxes of width w (in phase) centred on `centres`: depth, error and SNR
    normalised by the robust scatter of the SNRs over all phases (correlated noise). NaN if the
    box contains fewer than 5 points. `ph` is sorted."""
    ph3 = np.concatenate([ph - 1, ph, ph + 1])  # boxes that straddle phase 0/1
    cs = np.concatenate([[0.0], np.cumsum(np.concatenate([f, f, f]))])
    lo = np.searchsorted(ph3, centres - w / 2)
    hi = np.searchsorted(ph3, centres + w / 2)
    n = (hi - lo).astype(np.float64)
    ok = n >= 5
    depth = np.full(len(centres), np.nan)
    err = np.full(len(centres), np.nan)
    norm = np.full(len(centres), np.nan)
    if ok.sum() < 20:
        return depth, err, norm
    depth[ok] = med - (cs[hi[ok]] - cs[lo[ok]]) / n[ok]
    err[ok] = sigma / np.sqrt(n[ok])
    snr = depth[ok] / err[ok]
    spread = 1.4826 * float(np.median(np.abs(snr - np.median(snr))))
    norm[ok] = (snr - float(np.median(snr))) / max(spread, 1.0)
    return depth, err, norm


def secondary_scan(
    time: FloatArray, flux: FloatArray, period: float, t0: float, duration: float
) -> SecondaryScan | None:
    """Search for a secondary eclipse at all phases. On an eccentric orbit, it
    is not at phase 0.5 (real case TOI-1635.01: a 7.7% dip at phase 0.75, which the test
    at phase 0.5 did not see). Phase folding and cumulative sums: fast even on
    30 sectors.

    A real secondary eclipse repeats on every orbit; an isolated dip (transit of another
    planet, eclipse of a neighbouring binary, instrumental defect) does not. For the best phases
    of the scan, the depth is therefore measured orbit by orbit, and the significance kept
    comes from the MEDIAN of the per-orbit SNRs (insensitive to a minority of outlying orbits),
    scaled to a combined SNR and divided by the robust scatter of the scan (correlated
    noise). At least 3 orbits covering the phase are needed. Threshold calibrated on real TESS
    light curves (studies/transit_astrometry/calib_secondary_scan.py)."""
    out = ~in_transit(time, period, t0, 2.0 * duration)
    t, f = time[out], flux[out]
    if len(t) < 50:
        return None
    med = float(np.median(f))
    sigma = 1.4826 * float(np.median(np.abs(f - med)))
    if not sigma > 0:
        return None
    ph = np.mod((t - t0) / period, 1.0)
    order = np.argsort(ph)
    ph_s, f_s, t_s = ph[order], f[order], t[order]
    candidates = []
    for mult in SCAN_DURATIONS:
        w = mult * duration / period
        centres = np.arange(0.0, 1.0, max(w / 4, 1e-4))
        _, _, norm = _scan(ph_s, f_s, med, sigma, centres, w)
        if not np.isfinite(norm).any():
            continue
        spread = _spread(ph_s, f_s, med, sigma, centres, w)
        top = np.argsort(np.where(np.isfinite(norm), -norm, np.inf))[:15]
        candidates += [(float(centres[k]), w, spread) for k in top if np.isfinite(norm[k])]
    rng = np.random.default_rng(0)
    event_scale: dict[float, float] = {}
    best: SecondaryScan | None = None
    for c, w, _ in candidates:
        snr_k = _per_orbit_snr(t_s, f_s, ph_s, med, sigma, period, t0, c, w)
        if len(snr_k) < 3:
            continue
        if w not in event_scale:
            # real noise at the scale of an eclipse: same boxes, orbit by orbit, at 60 phases
            # drawn at random (correlated noise, stellar variability, other dips)
            ref = np.concatenate(
                [
                    _per_orbit_snr(t_s, f_s, ph_s, med, sigma, period, t0, float(x), w)
                    for x in rng.uniform(0, 1, 60)
                ]
            )
            event_scale[w] = (
                max(1.4826 * float(np.median(np.abs(ref - np.median(ref)))), 1.0)
                if len(ref) >= 20
                else math.inf
            )
        m = len(snr_k)
        stat = float(np.median(snr_k)) * math.sqrt(m) / 1.2533 / event_scale[w]
        if best is None or stat > best.sigma:
            sel = _box_index(ph_s, c, w)
            depth = med - float(np.mean(f_s[sel]))
            best = SecondaryScan(c, w * period, depth, sigma / math.sqrt(len(sel)), stat, m)
    return best


def _box_index(ph: FloatArray, c: float, w: float) -> npt.NDArray[np.int64]:
    """Indices of the points (sorted phases) in the box [c − w/2, c + w/2], modulo 1."""
    lo, hi = c - w / 2, c + w / 2
    segs = [(max(lo, 0.0), min(hi, 1.0))]
    if lo < 0:
        segs.append((lo + 1, 1.0))
    if hi > 1:
        segs.append((0.0, hi - 1))
    idx = [np.arange(*np.searchsorted(ph, [x0, x1])) for x0, x1 in segs]
    return np.concatenate(idx).astype(np.int64)


def _per_orbit_snr(
    t: FloatArray,
    f: FloatArray,
    ph: FloatArray,
    med: float,
    sigma: float,
    period: float,
    t0: float,
    c: float,
    w: float,
) -> FloatArray:
    """SNR of the dip in the box (phase c, width w), orbit by orbit (≥ 3 points);
    `ph` sorted, `t` and `f` in the same order."""
    sel = _box_index(ph, c, w)
    if len(sel) == 0:
        return np.zeros(0)
    cyc = np.round((t[sel] - t0) / period - c).astype(np.int64)
    cyc = cyc - int(np.min(cyc))
    n = np.bincount(cyc).astype(np.float64)
    tot = np.bincount(cyc, weights=f[sel])
    ok = n >= 3
    return np.asarray((med - tot[ok] / n[ok]) / (sigma / np.sqrt(n[ok])), dtype=np.float64)


def _spread(
    ph: FloatArray, f: FloatArray, med: float, sigma: float, centres: FloatArray, w: float
) -> float:
    """Robust scatter of the raw SNRs of the scan (≥ 1): correlated-noise factor."""
    depth, err, _ = _scan(ph, f, med, sigma, centres, w)
    snr = (depth / err)[np.isfinite(depth)]
    return max(1.4826 * float(np.median(np.abs(snr - np.median(snr)))), 1.0)


def secondary_eclipse(
    time: FloatArray, flux: FloatArray, period: float, t0: float, duration: float, th: Thresholds
) -> TestResult:
    primary = in_transit(time, period, t0, duration)
    t, f = time[~primary], flux[~primary]
    depth, err, snr, n_in = box_stats(t, f, period, t0 + 0.5 * period, duration)
    scan = secondary_scan(time, flux, period, t0, duration)
    if n_in < 3 and scan is None:
        return not_applicable(MODULE, "secondary_eclipse", "out-of-transit phases not covered")
    values = []
    fail = False
    if n_in >= 3:
        values += [Value("depth_secondary", depth, "frac", err, err), Value("sigma", snr, "sigma")]
        fail |= snr > th.f("secondary_max_sigma")
    if scan is not None:
        values += [
            Value("scan_phase", scan.phase, "phase"),
            Value("scan_depth", scan.depth, "frac", scan.err, scan.err),
            Value("scan_sigma", scan.sigma, "sigma"),
        ]
        fail |= scan.sigma > th.f("secondary_scan_max_sigma")
    return TestResult("secondary_eclipse", MODULE, values, "fail" if fail else "pass")


def trapezoid(t: FloatArray, depth: float, t14: float, ratio: float, dt: float) -> FloatArray:
    """Trapezoid centred on `dt`; `ratio` = total ingress + egress duration / t14 (0: box, 1: V)."""
    x = np.abs(t - dt)
    half = 0.5 * t14
    ingress = max(0.5 * ratio * t14, 1e-9)
    y = np.where(x <= half - ingress, depth, np.clip((half - x) / ingress, 0.0, 1.0) * depth)
    return np.asarray(1.0 - y, dtype=np.float64)


def fit_trapezoid(
    time: FloatArray, flux: FloatArray, period: float, t0: float, duration: float
) -> tuple[float, float, float, float]:
    x = phase(time, period, t0) * period
    sel = np.abs(x) < 1.5 * duration
    x, y = x[sel], flux[sel]
    d0 = max(float(np.median(y[np.abs(x) > duration]) - np.min(y)), 1e-5) if len(y) else 1e-3

    def resid(p: FloatArray) -> FloatArray:
        return trapezoid(x, p[0], p[1], p[2], p[3]) - y

    r = least_squares(
        resid,
        [d0, duration, 0.3, 0.0],
        bounds=(
            [0.0, 0.2 * duration, 0.0, -0.5 * duration],
            [1.0, 3 * duration, 1.0, 0.5 * duration],
        ),
    )
    return float(r.x[0]), float(r.x[1]), float(r.x[2]), float(r.x[3])


def v_shape(
    time: FloatArray, flux: FloatArray, period: float, t0: float, duration: float, th: Thresholds
) -> TestResult:
    if in_transit(time, period, t0, duration).sum() < 10:
        return not_applicable(MODULE, "v_shape", "fewer than 10 in-transit points")
    depth, t14, ratio, _ = fit_trapezoid(time, flux, period, t0, duration)
    verdict = "fail" if ratio > th.f("vshape_max_ratio") else "pass"
    return TestResult(
        "v_shape",
        MODULE,
        [
            Value("ingress_ratio", ratio),
            Value("trap_depth", depth, "frac"),
            Value("trap_t14", t14, "d"),
        ],
        verdict,
    )
