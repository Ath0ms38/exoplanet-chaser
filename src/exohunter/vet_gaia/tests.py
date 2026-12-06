"""Tests Gaia (module 5) : indicateurs statiques, repliement des vitesses radiales, photocentre,
profondeurs chromatiques, voisins. Fonctions pures, seuils lus dans `thresholds.yaml`."""

from __future__ import annotations

import math
from collections.abc import Mapping, Sequence
from dataclasses import dataclass

import numpy as np
from scipy.optimize import brentq
from scipy.stats import norm

from exohunter.detect.lightcurve import FloatArray, in_transit
from exohunter.vet_gaia.epochs import AstroEpochs, RvEpochs
from exohunter.vetting import TestResult, Thresholds, Value, inconclusive, not_applicable

MODULE = "vet_gaia"
G_SI = 6.674_30e-11
M_SUN = 1.988_409_87e30
DAY = 86400.0


# --------------------------------------------------------------------------- indicateurs statiques


def static_indicators(
    row: Mapping[str, float | None],
    nss_periods: Sequence[float],
    transit_period: float,
    th: Thresholds,
) -> TestResult:
    """RUWE, IPD multi-pics, solution orbitale NSS à la période du transit (ou au double)."""
    ruwe = row.get("ruwe")
    multi = row.get("ipd_frac_multi_peak")
    tol = th.f("nss_period_rel_tol")
    nss_match = any(
        abs(p - k * transit_period) / (k * transit_period) < tol
        for p in nss_periods
        for k in (1.0, 2.0)
    )
    values = [Value(k, v) for k, v in row.items() if k != "source_id"]
    values.append(Value("nss_solutions", float(len(nss_periods))))
    values.append(Value("nss_period_match", 1.0 if nss_match else 0.0))
    if nss_match:
        return TestResult(
            "static_indicators", MODULE, values, "fail", "orbite NSS à la période du transit"
        )
    flags = []
    if ruwe is not None and math.isfinite(ruwe) and ruwe > th.f("ruwe_max"):
        flags.append("RUWE élevé")
    if multi is not None and math.isfinite(multi) and multi > th.f("ipd_frac_multi_peak_max"):
        flags.append("images multi-pics")
    if flags:
        return TestResult("static_indicators", MODULE, values, "inconclusive", ", ".join(flags))
    return TestResult("static_indicators", MODULE, values, "pass")


# --------------------------------------------------------------------------- vitesses radiales


def companion_mass(period_d: float, k_kms: float, m_star_msun: float, ecc: float = 0.0) -> float:
    """Masse du compagnon (Msun) par la fonction de masse exacte, sin i = 1 (transit).

    (M_c)³ / (M_* + M_c)² = P K³ (1 − e²)^{3/2} / (2π G)
    """
    if k_kms <= 0:
        return 0.0
    f = period_d * DAY * (k_kms * 1e3) ** 3 * (1 - ecc**2) ** 1.5 / (2 * math.pi * G_SI) / M_SUN
    ms = m_star_msun

    def g(mc: float) -> float:
        return float(mc**3 / (ms + mc) ** 2 - f)

    hi = max(10.0 * ms, 1.0)
    while g(hi) < 0:
        hi *= 10
    return float(brentq(g, 0.0, hi, xtol=1e-12))


@dataclass(frozen=True)
class RvFit:
    gamma: float
    k: float
    k_err: float
    chi2_red: float
    n: int


def fit_circular_rv(rv: RvEpochs, period: float, t0: float, clip: float) -> RvFit:
    """Moindres carrés pondérés : v = γ − K sin(2π (t − t0) / P), avec rejet itératif à `clip` σ."""
    t, v, e = rv.t_bjd, rv.rv, rv.rv_err
    keep = np.ones(len(t), dtype=bool)
    for _ in range(3):
        a = np.stack([np.ones(keep.sum()), -np.sin(2 * np.pi * (t[keep] - t0) / period)], axis=1)
        w = 1.0 / e[keep]
        coef, *_ = np.linalg.lstsq(a * w[:, None], v[keep] * w, rcond=None)
        full = np.stack([np.ones(len(t)), -np.sin(2 * np.pi * (t - t0) / period)], axis=1)
        z = (v - full @ coef) / e
        mad = 1.4826 * float(np.median(np.abs(z[keep] - np.median(z[keep])))) or 1.0
        new = np.abs(z) < clip * max(mad, 1.0)
        if (new == keep).all() or new.sum() < 3:
            break
        keep = new
    a = np.stack([np.ones(keep.sum()), -np.sin(2 * np.pi * (t[keep] - t0) / period)], axis=1)
    w = 1.0 / e[keep]
    coef, *_ = np.linalg.lstsq(a * w[:, None], v[keep] * w, rcond=None)
    resid = (v[keep] - a @ coef) * w
    dof = max(int(keep.sum()) - 2, 1)
    chi2_red = float(resid @ resid) / dof
    cov = np.linalg.inv((a * w[:, None]).T @ (a * w[:, None])) * max(chi2_red, 1.0)
    return RvFit(
        float(coef[0]), float(coef[1]), float(math.sqrt(cov[1, 1])), chi2_red, int(keep.sum())
    )


def rv_fold(
    rv: RvEpochs, period: float, t0: float, m_star: float | None, th: Thresholds
) -> TestResult:
    n_min = th.i("rv_min_valid_epochs")
    base = {"n_valid": float(len(rv.t_bjd)), "n_total": float(rv.n_total)}
    if len(rv.t_bjd) < n_min:
        return not_applicable(MODULE, "rv_fold", f"moins de {n_min} vitesses valides", **base)
    if m_star is None or not math.isfinite(m_star) or m_star <= 0:
        return inconclusive(MODULE, "rv_fold", "masse stellaire inconnue", **base)
    fit = fit_circular_rv(rv, period, t0, th.f("rv_sigma_clip"))
    k95 = max(fit.k, 0.0) + 1.645 * fit.k_err
    mc = companion_mass(period, max(fit.k, 0.0), m_star)
    mc95 = companion_mass(period, k95, m_star)
    limit = th.f("rv_stellar_mass_msun")
    if fit.k / fit.k_err > 3 and mc > limit:
        verdict, note = "fail", "compagnon de masse stellaire"
    elif mc95 < limit:
        verdict, note = "pass", "compagnon stellaire exclu à 95 %"
    else:
        verdict, note = "inconclusive", "précision insuffisante"
    return TestResult(
        "rv_fold",
        MODULE,
        [
            Value("K", fit.k, "km/s", fit.k_err, fit.k_err),
            Value("K_95", k95, "km/s"),
            Value("M_companion", mc, "Msun"),
            Value("M_companion_95", mc95, "Msun"),
            Value("chi2_red", fit.chi2_red),
            Value("n_valid", float(fit.n)),
            Value("n_total", float(rv.n_total)),
        ],
        verdict,
        note,
    )


# --------------------------------------------------------------------------- photocentre


def _design(ep: AstroEpochs) -> FloatArray:
    tau = (ep.t_bjd - np.median(ep.t_bjd)) / 365.25
    s, c = np.sin(ep.theta), np.cos(ep.theta)
    return np.stack([s, c, ep.parallax_factor, tau * s, tau * c], axis=1)


def _chi2(a: FloatArray, y: FloatArray, w: FloatArray) -> tuple[float, FloatArray]:
    coef, *_ = np.linalg.lstsq(a * w[:, None], y * w, rcond=None)
    r = (y - a @ coef) * w
    return float(r @ r), coef


def photocenter_shift(ep: AstroEpochs, intr: np.ndarray) -> tuple[float, float, float, float]:
    """Δχ² entre le modèle à 5 paramètres et ce modèle + déplacement (a, b) pendant le transit."""
    base = _design(ep)
    w = 1.0 / ep.w_err
    chi_base, _ = _chi2(base, ep.w, w)
    aug = _augmented(ep, intr)
    chi_aug, coef = _chi2(aug, ep.w, w)
    cov = np.linalg.pinv((aug * w[:, None]).T @ (aug * w[:, None]))
    shift = float(np.hypot(coef[5], coef[6]))
    err = float(np.sqrt(max(cov[5, 5] + cov[6, 6], 0.0) / 2))
    return chi_base - chi_aug, shift, err, chi_base / max(len(ep.w) - 5, 1)


def _augmented(ep: AstroEpochs, intr: np.ndarray) -> FloatArray:
    ind = intr.astype(float)
    return np.hstack(
        [_design(ep), (ind * np.sin(ep.theta))[:, None], (ind * np.cos(ep.theta))[:, None]]
    )


def clip_astrometry(
    ep: AstroEpochs, clip: float, intr: np.ndarray
) -> tuple[AstroEpochs, np.ndarray]:
    """Retire les centroïdes aberrants (problème connu de DR4).

    Le rejet se fait sur le modèle qui inclut le déplacement pendant le transit : un vrai
    déplacement n'est donc pas pris pour une valeur aberrante.
    """
    a = _augmented(ep, intr)
    w = 1.0 / ep.w_err
    keep = np.ones(len(ep.w), dtype=bool)
    for _ in range(3):
        coef, *_ = np.linalg.lstsq(a[keep] * w[keep, None], ep.w[keep] * w[keep], rcond=None)
        z = (ep.w - a @ coef) * w
        mad = 1.4826 * float(np.median(np.abs(z[keep] - np.median(z[keep])))) or 1.0
        new = np.abs(z - np.median(z[keep])) < clip * mad
        if (new == keep).all():
            break
        keep = new
    kept = AstroEpochs(
        ep.t_bjd[keep], ep.w[keep], ep.w_err[keep], ep.theta[keep], ep.parallax_factor[keep]
    )
    return kept, intr[keep]


def photocenter_fold(
    ep: AstroEpochs, period: float, t0: float, duration: float, th: Thresholds
) -> TestResult:
    """Le photocentre bouge-t-il pendant le transit ? Significativité par permutations."""
    ep, intr = clip_astrometry(
        ep, th.f("astrometry_clip_sigma"), in_transit(ep.t_bjd, period, t0, duration)
    )
    n_in = int(intr.sum())
    if n_in < th.i("min_in_transit_epochs") or len(ep.w) - n_in < 10:
        return not_applicable(
            MODULE, "photocenter_fold", "trop peu d'époques en transit", n_in=float(n_in)
        )
    dchi, shift, err, chi2_red = photocenter_shift(ep, intr)
    rng = np.random.default_rng(th.i("seed"))
    n_perm = th.i("photocenter_n_permutations")
    floor_sigma = float(norm.isf(1.0 / (n_perm + 1) / 2))
    if floor_sigma <= th.f("photocenter_max_sigma"):
        raise ValueError(
            f"photocenter_n_permutations = {n_perm} ne permet pas d'atteindre "
            f"{th.f('photocenter_max_sigma')} σ (plafond {floor_sigma:.2f} σ) : augmenter le nombre"
        )
    exceed = 0
    for _ in range(n_perm):
        fake = np.zeros(len(ep.w), dtype=bool)
        fake[rng.choice(len(ep.w), n_in, replace=False)] = True
        exceed += photocenter_shift(ep, fake)[0] >= dchi
    p = (exceed + 1) / (n_perm + 1)
    sig = float(norm.isf(p / 2))
    verdict = "fail" if sig > th.f("photocenter_max_sigma") else "pass"
    return TestResult(
        "photocenter_fold",
        MODULE,
        [
            Value("shift", shift, "mas", err, err),
            Value("shift_95", shift + 1.96 * err, "mas"),
            Value("delta_chi2", dchi),
            Value("p_value", p),
            Value("sigma", sig, "sigma"),
            Value("n_in", float(n_in)),
            Value("chi2_red", chi2_red),
        ],
        verdict,
    )


# --------------------------------------------------------------------------- chromatique


def band_depth(
    t_bjd: FloatArray, mag: FloatArray, period: float, t0: float, duration: float
) -> tuple[float, float, int]:
    flux = 10 ** (-0.4 * (mag - np.median(mag)))
    intr = in_transit(t_bjd, period, t0, duration)
    n_in = int(intr.sum())
    if n_in == 0 or (~intr).sum() < 5:
        return float("nan"), float("nan"), n_in
    out = flux[~intr]
    ref = float(np.median(out))
    sigma = 1.4826 * float(np.median(np.abs(out - ref)))
    depth = 1.0 - float(np.mean(flux[intr])) / ref
    err = math.hypot(sigma / math.sqrt(n_in), 1.2533 * sigma / math.sqrt(len(out))) / ref
    return depth, err, n_in


def chromatic(
    bands: Mapping[str, tuple[FloatArray, FloatArray]],
    period: float,
    t0: float,
    duration: float,
    th: Thresholds,
) -> TestResult:
    """Profondeur en BP et en RP : un écart net trahit un mélange d'étoiles de couleurs différentes."""
    res = {b: band_depth(t, m, period, t0, duration) for b, (t, m) in bands.items()}
    values = []
    for b, (d, e, n) in res.items():
        values += [Value(f"depth_{b}", d, "frac", e, e), Value(f"n_in_{b}", float(n))]
    n_min = th.i("min_in_transit_epochs")
    if "BP" not in res or "RP" not in res or min(res["BP"][2], res["RP"][2]) < n_min:
        return TestResult(
            "chromatic", MODULE, values, "not_applicable", "trop peu d'époques BP/RP en transit"
        )
    (dbp, ebp, _), (drp, erp, _) = res["BP"], res["RP"]
    sig = abs(dbp - drp) / math.hypot(ebp, erp)
    ratio = dbp / drp if drp != 0 else float("nan")
    values += [Value("sigma_bp_rp", sig, "sigma"), Value("ratio_bp_rp", ratio)]
    off = not math.isfinite(ratio) or abs(ratio - 1) > th.f("chromatic_ld_tolerance")
    verdict = "fail" if sig > th.f("chromatic_max_sigma") and off else "pass"
    return TestResult("chromatic", MODULE, values, verdict)


# --------------------------------------------------------------------------- voisins


@dataclass(frozen=True)
class NeighbourRow:
    source_id: int
    sep_arcsec: float
    g_mag: float


def neighbours(
    target_g: float, rows: Sequence[NeighbourRow], depth: float | None, th: Thresholds
) -> TestResult:
    """Contamination par les voisins DR4 et voisins capables de produire la profondeur observée."""
    max_dmag = th.f("neighbour_max_delta_mag")
    near = [r for r in rows if math.isfinite(r.g_mag) and r.g_mag - target_g <= max_dmag]
    f_t = 1.0
    fluxes = [10 ** (-0.4 * (r.g_mag - target_g)) for r in near]
    total = f_t + sum(fluxes)
    contamination = sum(fluxes) / total
    mimic = 0
    if depth is not None and math.isfinite(depth) and depth > 0:
        mimic = sum(1 for f in fluxes if depth * total / f <= 1.0)
    values = [
        Value("n_neighbours", float(len(near))),
        Value("contamination", contamination, "frac"),
        Value("n_can_mimic", float(mimic)),
        Value(
            "brightest_dmag", min((r.g_mag - target_g for r in near), default=float("nan")), "mag"
        ),
        Value("nearest_sep", min((r.sep_arcsec for r in near), default=float("nan")), "arcsec"),
    ]
    if depth is None or not math.isfinite(depth):
        return TestResult("neighbours", MODULE, values, "inconclusive", "profondeur inconnue")
    if contamination > th.f("contamination_max") or mimic > 0:
        return TestResult(
            "neighbours", MODULE, values, "inconclusive", "voisin capable de produire le signal"
        )
    return TestResult("neighbours", MODULE, values, "pass")
