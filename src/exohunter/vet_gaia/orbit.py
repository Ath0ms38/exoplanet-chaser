"""Orbital motion of the photocentre in the Gaia DR4 epoch astrometry.

Each Gaia pass measures a single coordinate, along the scan ("AL"):

    w = Δα* sin θ + Δδ cos θ + ϖ f_AL + τ (μα* sin θ + μδ cos θ) + orbit

(θ: scan position angle, f_AL: parallax factor, τ: years since the reference epoch).
The 5-parameter model is linear. Once the period P, the eccentricity e
and the time of periastron Tp are fixed, the orbit is too, through the Thiele-Innes elements:

    Δα* = B X + G Y,   Δδ = A X + F Y,   X = cos E − e,   Y = √(1 − e²) sin E

(E: eccentric anomaly). For a transiting planet, the orbit is seen edge-on
(i ≈ 90°): the star oscillates along a line, w_orb = g(t) (c₁ sin θ + c₂ cos θ) with
g = (r/a) cos(ν + ω), which is only two linear parameters (amplitude and orientation).
The sign of g is absorbed by (c₁, c₂): the convention for ω (star or planet) only affects
the position of the periastron, deduced from the time of transit.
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
    """Eccentric anomaly (Newton's method, converges for e < 1)."""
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
    """Time of periastron deduced from the mid-transit time: true anomaly ν = 90° − ω, with ω
    the argument of periastron of the star in the radial-velocity sense (the usual convention of
    transit fits). Checked on TOI-2119 (Gaia DR4 SB1 orbit and TESS transit).
    Purely astrometric Gaia orbits leave ω undetermined to within 180° (on about
    1,000 stars that also have an SB1 orbit: half of the differences ≈ 0°, half ≈ 180°)."""
    nu = math.pi / 2 - math.radians(omega_deg)
    ecc = 2 * math.atan2(math.sqrt(1 - e) * math.sin(nu / 2), math.sqrt(1 + e) * math.cos(nu / 2))
    mean = ecc - e * math.sin(ecc)
    return t_c - period * mean / (2 * math.pi)


def edge_on_shape(
    t_jd: FloatArray, period: float, e: float, t_peri_jd: float, omega_deg: float
) -> FloatArray:
    """g(t) = (r/a) cos(ν + ω): projected displacement of an edge-on orbit."""
    x, y = xy(t_jd, period, e, t_peri_jd)
    w = math.radians(omega_deg)
    # r cos ν = a X, r sin ν = a Y  →  (r/a) cos(ν + ω) = X cos ω − Y sin ω
    return np.asarray(x * math.cos(w) - y * math.sin(w), dtype=np.float64)


def design_5p(ep: AstroEpochs, ref_jd: float) -> FloatArray:
    tau = (ep.t_bjd - ref_jd) / DAYS_PER_YEAR
    s, c = np.sin(ep.theta), np.cos(ep.theta)
    return np.stack([s, c, ep.parallax_factor, tau * s, tau * c], axis=1)


def thiele_innes_columns(ep: AstroEpochs, period: float, e: float, t_peri_jd: float) -> FloatArray:
    """Columns of the coefficients (A, B, F, G)."""
    x, y = xy(ep.t_bjd, period, e, t_peri_jd)
    s, c = np.sin(ep.theta), np.cos(ep.theta)
    return np.stack([x * c, x * s, y * c, y * s], axis=1)


def edge_on_columns(ep: AstroEpochs, shape: FloatArray) -> FloatArray:
    """Columns (c₁ = amplitude in right ascension, c₂ = in declination)."""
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
    """Iterative rejection of outlying measurements, on the full model (orbit included)."""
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
    """Comparison of "5 parameters" vs "5 parameters + orbit", noise rescaled."""

    base: Fit
    full: Fit
    noise_scale: float  # √reduced χ² of the full model (≥ 1)
    delta_chi2: float  # after rescaling
    n_orbit: int  # orbital parameters added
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
        """Probability of a Δχ² at least as large without an orbit (χ² law with n_orbit degrees)."""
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
    """Amplitude a₀ = √(c₁² + c₂²) (mas): fitted value, 95% upper bound, drawn median."""
    c = res.orbit_coef
    rng = np.random.default_rng(seed)
    draws = rng.multivariate_normal(c, res.orbit_cov, n_draw)
    amp = np.hypot(draws[:, 0], draws[:, 1])
    return float(np.hypot(*c)), float(np.percentile(amp, 95)), float(np.median(amp))


# ------------------------------------------------------------- orbit shape (e, ω)
#
# The circular model underestimates the mass when the orbit is elongated (checked on TOI-2119 b,
# e = 0.34: 55 MJ for circular, 74 MJ with the Gaia shape, 64–67 MJ published). So a list
# of shapes (e, ω) is fitted on the same measurements, then:
# - known shape (Gaia DR4 orbit, published eccentricity): only those shapes;
# - unknown shape: grid weighted by an eccentricity law, uniform ω (random
#   orientation); and a "safe" bound: the worst eccentricity up to e_max.
# Convention: ω of the star in the radial-velocity sense, transit at ν = 90° − ω.


@dataclass(frozen=True)
class ShapeFits:
    """Fits of the "edge-on orbit" for a list of shapes, same measurements."""

    e: FloatArray
    omega: FloatArray
    coef: FloatArray  # (n, 2): (c₁, c₂) in mas
    cov: FloatArray  # (n, 2, 2), noise rescaled
    delta_chi2: FloatArray  # (n,), noise rescaled
    log_evidence: FloatArray  # (n,), likelihood integrated over (c₁, c₂), up to a constant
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
    """Fit each shape (e[k], ω[k]) with the same measurement mask and the same noise
    factor, so that the Δχ² are comparable. Mask and noise: those of the best shape
    (a first pass on the circular orbit designates it). `error_scale` multiplies the
    errors (see EMPIRICAL_ERROR_SCALE)."""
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
    """Weighted least squares of each shape, the 5-parameter model being removed first
    (projection): raw Δχ², coefficients, inverse of the normal matrix, χ² without orbit."""
    w = 1.0 / ep.w_err[keep]
    q, _ = np.linalg.qr(base_a[keep] * w[:, None])
    y = ep.w[keep] * w
    r = y - q @ (q.T @ y)
    o = np.stack([c[keep] * w[:, None] for c in cols])  # (n_shapes, n, 2)
    o = o - np.einsum("ij,kjl->kil", q, np.einsum("ij,kil->kjl", q, o))
    m = np.einsum("kij,kil->kjl", o, o)
    b = np.einsum("kij,i->kj", o, r)
    m_inv = np.linalg.inv(m)
    coef = np.einsum("kjl,kl->kj", m_inv, b)
    return np.einsum("kj,kj->k", b, coef), coef, m_inv, float(r @ r)


@dataclass(frozen=True)
class AmplitudeSummary:
    """Posterior distribution of a₀ (mas): median, 16%, 84%, 95% bound."""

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
    """Mixture of the shapes, weighted by prior × integrated likelihood; uniform prior
    on (c₁, c₂), like `edge_on_amplitude`."""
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


# Empirical error factor, measured on real data (check 6, 6 Dec 2026): 146 TESS eclipsing
# binaries whose velocity orbit (Gaia SB1) predicts the star's motion. Without the
# factor, the predicted value is below the 95% bound in only 84% of cases (|z| < 1.96); with
# ×2, 95% (and 83% within the "68%" interval, hence cautious). No bias (measured/predicted 1.02).
EMPIRICAL_ERROR_SCALE = 2.0

E_GRID = np.round(np.arange(0.0, 0.901, 0.05), 2)
KIPPING_BETA = (0.867, 3.03)  # eccentricity law of radial-velocity planets (Kipping 2013)


def shape_grid(
    e_values: FloatArray, n_omega: int = 36
) -> tuple[FloatArray, FloatArray, FloatArray]:
    """Shapes (e, ω); for e = 0, ω changes nothing: a single shape. Also returns the index
    of the eccentricity of each shape."""
    es, ws, idx = [], [], []
    for i, ev in enumerate(np.asarray(e_values, dtype=np.float64)):
        omegas = [90.0] if ev == 0 else list(np.arange(n_omega) * 360.0 / n_omega)
        es += [ev] * len(omegas)
        ws += omegas
        idx += [i] * len(omegas)
    return np.array(es), np.array(ws), np.array(idx)


def e_prior_weights(e_values: FloatArray, beta: tuple[float, float] = KIPPING_BETA) -> FloatArray:
    """Weight of each grid node: integral of the beta law over its cell (the last
    cell extends up to e = 1)."""
    from scipy.stats import beta as beta_law

    ev = np.asarray(e_values, dtype=np.float64)
    edges = np.concatenate([[0.0], (ev[1:] + ev[:-1]) / 2, [1.0]])
    return np.diff(beta_law.cdf(edges, *beta))


def thiele_innes_semi_major(a: float, b: float, f: float, g: float) -> float:
    """Semi-major axis (mas) from the Thiele-Innes elements (classical formulas)."""
    u = (a * a + b * b + f * f + g * g) / 2
    v = a * g - b * f
    return math.sqrt(u + math.sqrt(max((u + v) * (u - v), 0.0)))


def star_orbit_mas(period_d: float, m_star: float, m_comp: float, parallax_mas: float) -> float:
    """Semi-major axis of the star's orbit (mas) for a dark companion of mass m_comp (M☉)."""
    a_rel = float(((m_star + m_comp) * (period_d / DAYS_PER_YEAR) ** 2) ** (1 / 3))  # UA
    return a_rel * m_comp / (m_star + m_comp) * parallax_mas


def companion_mass(a0_mas: float, period_d: float, m_star: float, parallax_mas: float) -> float:
    """Mass (M☉) of a dark companion producing a photocentre semi-major axis a₀."""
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
