"""Tests photométriques : pair/impair, éclipse secondaire, forme en V."""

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
    """Profondeurs des transits pairs et impairs.

    La différence se calcule secteur par secteur, puis se combine : la profondeur varie d'un
    secteur à l'autre (chaînes SPOC, TESS-SPOC, QLP, cadences différentes), et mélanger les
    secteurs crée une fausse différence (cas réel TOI-5330, 5 décembre 2026). L'erreur est
    agrandie quand les secteurs se contredisent plus que leur bruit ne le permet.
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
        return not_applicable(MODULE, "odd_even", "il faut au moins un transit pair et un impair")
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


SCAN_DURATIONS = (0.4, 0.7, 1.0, 1.5)  # × durée du transit (orbite excentrique : durée différente)


@dataclass(frozen=True)
class SecondaryScan:
    phase: float  # phase (fraction de période depuis le transit) du creux le plus significatif
    duration: float  # j
    depth: float
    err: float
    sigma: float  # significativité normalisée par la dispersion des autres phases (bruit corrélé)
    n_orbits: int  # orbites couvrant la phase du creux


def _scan(
    ph: FloatArray, f: FloatArray, med: float, sigma: float, centres: FloatArray, w: float
) -> tuple[FloatArray, FloatArray, FloatArray]:
    """Boîtes de largeur w (en phase) centrées sur `centres` : profondeur, erreur et SNR
    normalisé par la dispersion robuste des SNR de toutes les phases (bruit corrélé). NaN si la
    boîte contient moins de 5 points. `ph` est trié."""
    ph3 = np.concatenate([ph - 1, ph, ph + 1])  # boîtes qui chevauchent la phase 0/1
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
    """Recherche d'une éclipse secondaire à toutes les phases. Sur une orbite excentrique, elle
    n'est pas à la phase 0,5 (cas réel TOI-1635.01 : creux de 7,7 % à la phase 0,75, que le test
    à la phase 0,5 ne voyait pas). Repliement en phase et sommes cumulées : rapide même sur
    30 secteurs.

    Une vraie éclipse secondaire se répète à chaque orbite ; un creux isolé (transit d'une autre
    planète, éclipse d'une binaire voisine, défaut instrumental) non. Pour les meilleures phases
    du balayage, la profondeur est donc mesurée orbite par orbite, et la significativité retenue
    vient de la MÉDIANE des SNR par orbite (insensible à une minorité d'orbites aberrantes), mise
    à l'échelle d'un SNR combiné et divisée par la dispersion robuste du balayage (bruit
    corrélé). Il faut au moins 3 orbites couvrant la phase. Seuil calibré sur de vraies courbes
    TESS (studies/transit_astrometry/calib_secondary_scan.py)."""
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
            # bruit réel à l'échelle d'une éclipse : mêmes boîtes, orbite par orbite, à 60 phases
            # tirées au hasard (bruit corrélé, variabilité de l'étoile, autres creux)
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
    """Indices des points (phases triées) dans la boîte [c − w/2, c + w/2], modulo 1."""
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
    """SNR du creux dans la boîte (phase c, largeur w), orbite par orbite (≥ 3 points) ;
    `ph` trié, `t` et `f` dans le même ordre."""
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
    """Dispersion robuste des SNR bruts du balayage (≥ 1) : facteur du bruit corrélé."""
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
        return not_applicable(MODULE, "secondary_eclipse", "phases hors transit non couvertes")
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
    """Trapèze centré en `dt` ; `ratio` = durée totale d'entrée + sortie / t14 (0 : boîte, 1 : V)."""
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
        return not_applicable(MODULE, "v_shape", "moins de 10 points en transit")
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
