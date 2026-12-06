"""Mouvement orbital du photocentre dans l'astrométrie par époque de Gaia DR4.

Chaque passage Gaia mesure une seule coordonnée, le long du balayage (« AL ») :

    w = Δα* sin θ + Δδ cos θ + ϖ f_AL + τ (μα* sin θ + μδ cos θ) + orbite

(θ : angle de position du balayage, f_AL : facteur de parallaxe, τ : années depuis l'époque
de référence). Le modèle à 5 paramètres est linéaire. Une fois la période P, l'excentricité e
et l'instant de périastre Tp fixés, l'orbite l'est aussi, par les éléments de Thiele-Innes :

    Δα* = B X + G Y,   Δδ = A X + F Y,   X = cos E − e,   Y = √(1 − e²) sin E

(E : anomalie excentrique). Pour une planète en transit, l'orbite est vue par la tranche
(i ≈ 90°) : l'étoile oscille sur une droite, w_orb = g(t) (c₁ sin θ + c₂ cos θ) avec
g = (r/a) cos(ν + ω), soit deux paramètres linéaires seulement (amplitude et orientation).
Le signe de g est absorbé par (c₁, c₂) : la convention de ω (étoile ou planète) ne joue
que sur la position du périastre, déduite de l'instant du transit.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np

from exohunter.detect.lightcurve import FloatArray
from exohunter.vet_gaia.epochs import AstroEpochs

DAYS_PER_YEAR = 365.25
J2000_JD = 2451545.0
MSUN_PER_MJUP = 1.0 / 1047.57


def year_to_jd(year: float) -> float:
    return J2000_JD + (year - 2000.0) * DAYS_PER_YEAR


def kepler_e(mean_anomaly: FloatArray, e: float) -> FloatArray:
    """Anomalie excentrique (méthode de Newton, convergence pour e < 1)."""
    m = np.mod(mean_anomaly, 2 * np.pi)
    big = m if e < 0.8 else np.full_like(m, np.pi)
    ecc = np.array(big, dtype=np.float64)
    for _ in range(50):
        d = (ecc - e * np.sin(ecc) - m) / (1 - e * np.cos(ecc))
        ecc -= d
        if np.max(np.abs(d)) < 1e-12:
            break
    return ecc


def xy(
    t_jd: FloatArray, period: float, e: float, t_peri_jd: float
) -> tuple[FloatArray, FloatArray]:
    ecc = kepler_e(2 * np.pi * (t_jd - t_peri_jd) / period, e)
    return np.cos(ecc) - e, math.sqrt(1 - e * e) * np.sin(ecc)


def t_peri_from_transit(t_c: float, period: float, e: float, omega_deg: float) -> float:
    """Instant de périastre déduit du milieu de transit : vraie anomalie ν = 90° − ω, avec ω
    l'argument du périastre de l'étoile au sens des vitesses radiales (convention habituelle des
    ajustements de transit). Vérifié sur TOI-2119 (orbite SB1 de Gaia DR4 et transit TESS).
    Les orbites Gaia purement astrométriques laissent ω indéterminé à 180° près (sur environ
    1 000 étoiles ayant aussi une orbite SB1 : moitié d'écarts ≈ 0°, moitié ≈ 180°)."""
    nu = math.pi / 2 - math.radians(omega_deg)
    ecc = 2 * math.atan2(math.sqrt(1 - e) * math.sin(nu / 2), math.sqrt(1 + e) * math.cos(nu / 2))
    mean = ecc - e * math.sin(ecc)
    return t_c - period * mean / (2 * math.pi)


def edge_on_shape(
    t_jd: FloatArray, period: float, e: float, t_peri_jd: float, omega_deg: float
) -> FloatArray:
    """g(t) = (r/a) cos(ν + ω) : déplacement projeté d'une orbite vue par la tranche."""
    x, y = xy(t_jd, period, e, t_peri_jd)
    w = math.radians(omega_deg)
    # r cos ν = a X, r sin ν = a Y  →  (r/a) cos(ν + ω) = X cos ω − Y sin ω
    return np.asarray(x * math.cos(w) - y * math.sin(w), dtype=np.float64)


def design_5p(ep: AstroEpochs, ref_jd: float) -> FloatArray:
    tau = (ep.t_bjd - ref_jd) / DAYS_PER_YEAR
    s, c = np.sin(ep.theta), np.cos(ep.theta)
    return np.stack([s, c, ep.parallax_factor, tau * s, tau * c], axis=1)


def thiele_innes_columns(ep: AstroEpochs, period: float, e: float, t_peri_jd: float) -> FloatArray:
    """Colonnes des coefficients (A, B, F, G)."""
    x, y = xy(ep.t_bjd, period, e, t_peri_jd)
    s, c = np.sin(ep.theta), np.cos(ep.theta)
    return np.stack([x * c, x * s, y * c, y * s], axis=1)


def edge_on_columns(ep: AstroEpochs, shape: FloatArray) -> FloatArray:
    """Colonnes (c₁ = amplitude en ascension droite, c₂ = en déclinaison)."""
    return np.stack([shape * np.sin(ep.theta), shape * np.cos(ep.theta)], axis=1)


@dataclass(frozen=True)
class Fit:
    coef: FloatArray
    cov: FloatArray
    chi2: float
    n: int

    @property
    def dof(self) -> int:
        return max(self.n - len(self.coef), 1)


def wls(a: FloatArray, y: FloatArray, err: FloatArray) -> Fit:
    w = 1.0 / err
    aw = a * w[:, None]
    coef, *_ = np.linalg.lstsq(aw, y * w, rcond=None)
    r = (y - a @ coef) * w
    return Fit(coef, np.linalg.pinv(aw.T @ aw), float(r @ r), len(y))


def robust_mask(a: FloatArray, y: FloatArray, err: FloatArray, clip: float) -> np.ndarray:
    """Rejet itératif des mesures aberrantes, sur le modèle complet (orbite comprise)."""
    keep = np.ones(len(y), dtype=bool)
    for _ in range(5):
        f = wls(a[keep], y[keep], err[keep])
        z = (y - a @ f.coef) / err
        mad = 1.4826 * float(np.median(np.abs(z[keep] - np.median(z[keep])))) or 1.0
        new = np.abs(z - np.median(z[keep])) < clip * max(mad, 1.0)
        if (new == keep).all() or new.sum() < a.shape[1] + 3:
            break
        keep = new
    return keep


@dataclass(frozen=True)
class OrbitResult:
    """Comparaison « 5 paramètres » / « 5 paramètres + orbite », bruit renormalisé."""

    base: Fit
    full: Fit
    noise_scale: float  # √χ²_réduit du modèle complet (≥ 1)
    delta_chi2: float  # après renormalisation
    n_orbit: int  # paramètres orbitaux ajoutés
    n_used: int
    n_total: int

    @property
    def orbit_coef(self) -> FloatArray:
        return self.full.coef[5:]

    @property
    def orbit_cov(self) -> FloatArray:
        return self.full.cov[5:, 5:] * self.noise_scale**2

    @property
    def false_alarm(self) -> float:
        """Probabilité d'un Δχ² au moins aussi grand sans orbite (loi du χ² à n_orbit degrés)."""
        from scipy.stats import chi2

        return float(chi2.sf(self.delta_chi2, self.n_orbit))


def fit_orbit(
    ep: AstroEpochs, ref_jd: float, orbit_cols: FloatArray, clip: float = 5.0
) -> OrbitResult:
    base_a = design_5p(ep, ref_jd)
    full_a = np.hstack([base_a, orbit_cols])
    keep = robust_mask(full_a, ep.w, ep.w_err, clip)
    full = wls(full_a[keep], ep.w[keep], ep.w_err[keep])
    base = wls(base_a[keep], ep.w[keep], ep.w_err[keep])
    scale = math.sqrt(max(full.chi2 / full.dof, 1.0))
    return OrbitResult(
        base,
        full,
        scale,
        (base.chi2 - full.chi2) / scale**2,
        orbit_cols.shape[1],
        int(keep.sum()),
        len(ep.w),
    )


def edge_on_amplitude(
    res: OrbitResult, n_draw: int = 20000, seed: int = 0
) -> tuple[float, float, float]:
    """Amplitude a₀ = √(c₁² + c₂²) (mas) : valeur ajustée, borne supérieure à 95 %, médiane tirée."""
    c = res.orbit_coef
    rng = np.random.default_rng(seed)
    draws = rng.multivariate_normal(c, res.orbit_cov, n_draw)
    amp = np.hypot(draws[:, 0], draws[:, 1])
    return float(np.hypot(*c)), float(np.percentile(amp, 95)), float(np.median(amp))


# ------------------------------------------------------------- forme de l'orbite (e, ω)
#
# Le modèle circulaire sous-estime la masse quand l'orbite est allongée (vérifié sur TOI-2119 b,
# e = 0,34 : 55 MJ en circulaire, 74 MJ avec la forme de Gaia, 64–67 MJ publiés). On ajuste
# donc une liste de formes (e, ω) sur les mêmes mesures, puis :
# - forme connue (orbite Gaia DR4, excentricité publiée) : seules ces formes ;
# - forme inconnue : grille pondérée par une loi d'excentricité, ω uniforme (orientation au
#   hasard) ; et une borne « sûre » : la pire des excentricités jusqu'à e_max.
# Convention : ω de l'étoile au sens des vitesses radiales, transit à ν = 90° − ω.


@dataclass(frozen=True)
class ShapeFits:
    """Ajustements « orbite vue par la tranche » pour une liste de formes, mêmes mesures."""

    e: FloatArray
    omega: FloatArray
    coef: FloatArray  # (n, 2) : (c₁, c₂) en mas
    cov: FloatArray  # (n, 2, 2), bruit renormalisé
    delta_chi2: FloatArray  # (n,), bruit renormalisé
    log_evidence: FloatArray  # (n,), vraisemblance intégrée sur (c₁, c₂), à une constante près
    noise_scale: float
    n_used: int


def edge_on_shape_columns(
    ep: AstroEpochs, period: float, t_c: float, e: float, omega_deg: float
) -> FloatArray:
    tp = t_peri_from_transit(t_c, period, e, omega_deg)
    return edge_on_columns(ep, edge_on_shape(ep.t_bjd, period, e, tp, omega_deg))


def edge_on_shape_fits(
    ep: AstroEpochs,
    ref_jd: float,
    period: float,
    t_c: float,
    e: FloatArray,
    omega_deg: FloatArray,
    clip: float = 5.0,
    error_scale: float = 1.0,
) -> ShapeFits:
    """Ajuste chaque forme (e[k], ω[k]) avec le même masque de mesures et le même facteur de
    bruit, pour que les Δχ² soient comparables. Masque et bruit : ceux de la meilleure forme
    (une première passe sur l'orbite circulaire la désigne). `error_scale` multiplie les
    erreurs (voir EMPIRICAL_ERROR_SCALE)."""
    e_arr = np.asarray(e, dtype=np.float64)
    w_arr = np.asarray(omega_deg, dtype=np.float64)
    base_a = design_5p(ep, ref_jd)
    cols = [
        edge_on_shape_columns(ep, period, t_c, float(ek), float(wk))
        for ek, wk in zip(e_arr, w_arr, strict=True)
    ]
    circular = edge_on_shape_columns(ep, period, t_c, 0.0, 90.0)
    keep = robust_mask(np.hstack([base_a, circular]), ep.w, ep.w_err, clip)
    d2, _, _, _ = _project(base_a, cols, ep, keep)
    best = int(np.argmax(d2))
    keep = robust_mask(np.hstack([base_a, cols[best]]), ep.w, ep.w_err, clip)
    d2, coef, m_inv, chi2_base = _project(base_a, cols, ep, keep)
    n_used = int(keep.sum())
    dof = max(n_used - base_a.shape[1] - 2, 1)
    scale = math.sqrt(max((chi2_base - float(np.max(d2))) / dof, 1.0)) * error_scale
    cov = m_inv * scale**2
    _, logdet = np.linalg.slogdet(cov)
    return ShapeFits(
        e_arr,
        w_arr,
        coef,
        cov,
        d2 / scale**2,
        d2 / (2 * scale**2) + 0.5 * logdet,
        scale,
        n_used,
    )


def _project(
    base_a: FloatArray, cols: list[FloatArray], ep: AstroEpochs, keep: np.ndarray
) -> tuple[FloatArray, FloatArray, FloatArray, float]:
    """Moindres carrés pondérés de chaque forme, le modèle à 5 paramètres étant retiré d'abord
    (projection) : Δχ² brut, coefficients, inverse de la matrice normale, χ² sans orbite."""
    w = 1.0 / ep.w_err[keep]
    q, _ = np.linalg.qr(base_a[keep] * w[:, None])
    y = ep.w[keep] * w
    r = y - q @ (q.T @ y)
    o = np.stack([c[keep] * w[:, None] for c in cols])  # (n_formes, n, 2)
    o = o - np.einsum("ij,kjl->kil", q, np.einsum("ij,kil->kjl", q, o))
    m = np.einsum("kij,kil->kjl", o, o)
    b = np.einsum("kij,i->kj", o, r)
    m_inv = np.linalg.inv(m)
    coef = np.einsum("kjl,kl->kj", m_inv, b)
    return np.einsum("kj,kj->k", b, coef), coef, m_inv, float(r @ r)


@dataclass(frozen=True)
class AmplitudeSummary:
    """Loi a posteriori de a₀ (mas) : médiane, 16 %, 84 %, borne à 95 %."""

    median: float
    lo: float
    hi: float
    up95: float


def amplitude_posterior(
    fits: ShapeFits,
    log_prior: FloatArray,
    select: np.ndarray | None = None,
    n_draw: int = 20000,
    seed: int = 0,
) -> AmplitudeSummary:
    """Mélange des formes, pondérées par loi a priori × vraisemblance intégrée ; a priori uniforme
    sur (c₁, c₂), comme `edge_on_amplitude`."""
    sel = np.ones(len(fits.e), dtype=bool) if select is None else select
    lw = np.where(sel, np.asarray(log_prior, dtype=np.float64) + fits.log_evidence, -np.inf)
    p = np.exp(lw - lw.max())
    p /= p.sum()
    rng = np.random.default_rng(seed)
    counts = rng.multinomial(n_draw, p)
    amps = [
        np.hypot(*rng.multivariate_normal(fits.coef[k], fits.cov[k], n).T)
        for k, n in enumerate(counts)
        if n
    ]
    a = np.concatenate(amps)
    q50, q16, q84, q95 = np.percentile(a, [50, 16, 84, 95])
    return AmplitudeSummary(float(q50), float(q16), float(q84), float(q95))


# Facteur d'erreur empirique, mesuré sur de vraies données (contrôle 6, 6 déc. 2026) : 146 binaires
# à éclipses TESS dont l'orbite en vitesse (Gaia SB1) prédit le mouvement de l'étoile. Sans
# facteur, la valeur prédite n'est sous la borne à 95 % que dans 84 % des cas (|z| < 1,96) ; avec
# ×2, 95 % (et 83 % dans l'intervalle « à 68 % », donc prudent). Aucun biais (mesuré/prédit 1,02).
EMPIRICAL_ERROR_SCALE = 2.0

E_GRID = np.round(np.arange(0.0, 0.901, 0.05), 2)
KIPPING_BETA = (0.867, 3.03)  # loi d'excentricité des planètes à vitesses radiales (Kipping 2013)


def shape_grid(
    e_values: FloatArray, n_omega: int = 36
) -> tuple[FloatArray, FloatArray, FloatArray]:
    """Formes (e, ω) ; pour e = 0, ω ne change rien : une seule forme. Rend aussi l'indice
    de l'excentricité de chaque forme."""
    es, ws, idx = [], [], []
    for i, ev in enumerate(np.asarray(e_values, dtype=np.float64)):
        omegas = [90.0] if ev == 0 else list(np.arange(n_omega) * 360.0 / n_omega)
        es += [ev] * len(omegas)
        ws += omegas
        idx += [i] * len(omegas)
    return np.array(es), np.array(ws), np.array(idx)


def e_prior_weights(e_values: FloatArray, beta: tuple[float, float] = KIPPING_BETA) -> FloatArray:
    """Poids de chaque nœud de la grille : intégrale de la loi bêta sur sa cellule (la dernière
    cellule s'étend jusqu'à e = 1)."""
    from scipy.stats import beta as beta_law

    ev = np.asarray(e_values, dtype=np.float64)
    edges = np.concatenate([[0.0], (ev[1:] + ev[:-1]) / 2, [1.0]])
    return np.diff(beta_law.cdf(edges, *beta))


def thiele_innes_semi_major(a: float, b: float, f: float, g: float) -> float:
    """Demi-grand axe (mas) depuis les éléments de Thiele-Innes (formules classiques)."""
    u = (a * a + b * b + f * f + g * g) / 2
    v = a * g - b * f
    return math.sqrt(u + math.sqrt(max((u + v) * (u - v), 0.0)))


def star_orbit_mas(period_d: float, m_star: float, m_comp: float, parallax_mas: float) -> float:
    """Demi-grand axe de l'orbite de l'étoile (mas) pour un compagnon sombre de masse m_comp (M☉)."""
    a_rel = float(((m_star + m_comp) * (period_d / DAYS_PER_YEAR) ** 2) ** (1 / 3))  # UA
    return a_rel * m_comp / (m_star + m_comp) * parallax_mas


def companion_mass(a0_mas: float, period_d: float, m_star: float, parallax_mas: float) -> float:
    """Masse (M☉) d'un compagnon sombre produisant un demi-grand axe a₀ du photocentre."""
    lo, hi = 0.0, 10.0 * max(m_star, 0.1)
    if star_orbit_mas(period_d, m_star, hi, parallax_mas) < a0_mas:
        return math.inf
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        if star_orbit_mas(period_d, m_star, mid, parallax_mas) < a0_mas:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)
