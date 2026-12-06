"""Orbite du photocentre : injection puis recouvrement sur des époques Gaia simulées."""

from __future__ import annotations

import math

import numpy as np
import pytest

from exohunter.vet_gaia import orbit
from exohunter.vet_gaia.epochs import AstroEpochs

REF = orbit.year_to_jd(2017.5)


def epochs(
    signal: np.ndarray | None = None, n: int = 80, err: float = 0.03, seed: int = 1
) -> AstroEpochs:
    rng = np.random.default_rng(seed)
    t = np.sort(rng.uniform(orbit.year_to_jd(2014.6), orbit.year_to_jd(2020.0), n))
    theta = rng.uniform(0, 2 * np.pi, n)
    pf = 0.8 * np.sin(2 * np.pi * (t - REF) / 365.25 + rng.uniform(0, 0.3, n))
    ep0 = AstroEpochs(t, np.zeros(n), np.full(n, err), theta, pf)
    truth = np.array([0.4, -0.2, 12.0, 5.0, -3.0])  # Δα*, Δδ, ϖ, μα*, μδ
    w = orbit.design_5p(ep0, REF) @ truth + rng.normal(0, err, n)
    if signal is not None:
        w = w + signal
    return AstroEpochs(t, w, np.full(n, err), theta, pf)


def test_five_parameter_fit_recovers_parallax_and_motion() -> None:
    ep = epochs()
    f = orbit.wls(orbit.design_5p(ep, REF), ep.w, ep.w_err)
    assert f.coef[2] == pytest.approx(12.0, abs=0.05)
    assert f.coef[3:] == pytest.approx([5.0, -3.0], abs=0.05)
    assert f.chi2 / f.dof == pytest.approx(1.0, abs=0.4)


def test_thiele_innes_recovery() -> None:
    base = epochs()
    a, b, f_, g = 0.3, -0.5, 0.4, 0.2
    per, e, tp = 400.0, 0.3, orbit.year_to_jd(2016.0)
    cols = orbit.thiele_innes_columns(base, per, e, tp)
    ep = epochs(cols @ np.array([a, b, f_, g]))
    res = orbit.fit_orbit(ep, REF, orbit.thiele_innes_columns(ep, per, e, tp))
    assert res.orbit_coef == pytest.approx([a, b, f_, g], abs=0.03)
    assert res.false_alarm < 1e-10
    assert orbit.thiele_innes_semi_major(a, b, f_, g) >= math.hypot(a, b) * 0.99


def test_edge_on_amplitude_detected_and_null_bounded() -> None:
    base = epochs()
    per, e, omega = 150.0, 0.0, 90.0
    tp = orbit.t_peri_from_transit(orbit.year_to_jd(2018.1), per, e, omega)
    shape = orbit.edge_on_shape(base.t_bjd, per, e, tp, omega)
    # a₀ = 0,040 mas : avec 80 mesures à 0,03 mas, l'erreur sur a₀ vaut ≈ 0,007 mas
    c1, c2 = 0.024, -0.032
    ep = epochs(orbit.edge_on_columns(base, shape) @ np.array([c1, c2]))
    res = orbit.fit_orbit(
        ep, REF, orbit.edge_on_columns(ep, orbit.edge_on_shape(ep.t_bjd, per, e, tp, omega))
    )
    amp, _, _ = orbit.edge_on_amplitude(res)
    assert amp == pytest.approx(0.040, abs=0.015) and res.delta_chi2 > 16
    null = epochs(seed=1)
    res0 = orbit.fit_orbit(
        null, REF, orbit.edge_on_columns(null, orbit.edge_on_shape(null.t_bjd, per, e, tp, omega))
    )
    _, up0, _ = orbit.edge_on_amplitude(res0)
    assert res0.false_alarm > 1e-3 and up0 < 0.03


def test_edge_on_shape_is_zero_at_transit() -> None:
    for e, omega in [(0.0, 90.0), (0.5, 30.0), (0.9, 300.0)]:
        tc = 2458000.0
        tp = orbit.t_peri_from_transit(tc, 111.4, e, omega)
        # ω de la planète : à mi-transit ν + ω_planète = 90°, la projection sur le ciel s'annule
        g = orbit.edge_on_shape(np.array([tc]), 111.4, e, tp, omega)
        assert abs(float(g[0])) < 1e-9


def test_companion_mass_inverts_star_orbit() -> None:
    a0 = orbit.star_orbit_mas(111.4, 1.0, 4.0 * orbit.MSUN_PER_MJUP, 15.0)
    m = orbit.companion_mass(a0, 111.4, 1.0, 15.0)
    assert m / orbit.MSUN_PER_MJUP == pytest.approx(4.0, rel=1e-6)


def _inject(
    e: float, omega: float, c: tuple[float, float], per: float, tc: float, seed: int = 1
) -> AstroEpochs:
    base = epochs(seed=seed)
    sig = orbit.edge_on_shape_columns(base, per, tc, e, omega) @ np.array(c)
    return epochs(sig, seed=seed)


def test_shape_fits_agree_with_single_fit() -> None:
    per, tc = 37.0, orbit.year_to_jd(2017.9)
    ep = _inject(0.3, 120.0, (0.03, 0.04), per, tc)
    fits = orbit.edge_on_shape_fits(ep, REF, per, tc, np.array([0.3]), np.array([120.0]))
    res = orbit.fit_orbit(ep, REF, orbit.edge_on_shape_columns(ep, per, tc, 0.3, 120.0))
    assert fits.delta_chi2[0] == pytest.approx(res.delta_chi2, rel=1e-6)
    assert fits.coef[0] == pytest.approx(res.orbit_coef, abs=1e-9)
    assert fits.cov[0] == pytest.approx(res.orbit_cov, rel=1e-6)


def test_eccentric_orbit_mass_recovered_with_shape_and_by_marginalising() -> None:
    # Orbite allongée (e = 0,5), a₀ = 0,080 mas : le modèle circulaire la sous-estime.
    per, tc, e, omega = 23.0, orbit.year_to_jd(2017.3), 0.5, 200.0
    ep = _inject(e, omega, (0.048, -0.064), per, tc)
    circ = orbit.edge_on_amplitude(
        orbit.fit_orbit(ep, REF, orbit.edge_on_shape_columns(ep, per, tc, 0.0, 90.0))
    )[0]
    known = orbit.edge_on_shape_fits(ep, REF, per, tc, np.array([e]), np.array([omega]))
    post_known = orbit.amplitude_posterior(known, np.zeros(1))
    es, ws, _ = orbit.shape_grid(orbit.E_GRID)
    grid = orbit.edge_on_shape_fits(ep, REF, per, tc, es, ws)
    _, _, idx = orbit.shape_grid(orbit.E_GRID)
    lp = np.log(orbit.e_prior_weights(orbit.E_GRID))[idx] - np.log(np.bincount(idx))[idx]
    post = orbit.amplitude_posterior(grid, lp)
    assert circ < 0.85 * 0.080
    assert post_known.median == pytest.approx(0.080, abs=0.02)  # erreur ≈ 0,008 mas
    assert post.median == pytest.approx(0.080, abs=0.025) and post.up95 > 0.080
    assert abs(grid.e[int(np.argmax(grid.delta_chi2))] - e) <= 0.15


def test_safe_limit_is_not_below_prior_limit() -> None:
    per, tc = 61.0, orbit.year_to_jd(2018.4)
    ep = _inject(0.45, 300.0, (0.015, 0.02), per, tc, seed=4)
    es, ws, idx = orbit.shape_grid(orbit.E_GRID)
    grid = orbit.edge_on_shape_fits(ep, REF, per, tc, es, ws)
    lp = np.log(orbit.e_prior_weights(orbit.E_GRID))[idx] - np.log(np.bincount(idx))[idx]
    marg = orbit.amplitude_posterior(grid, lp).up95
    safe = max(
        orbit.amplitude_posterior(grid, np.zeros(len(es)), select=es == ev).up95
        for ev in orbit.E_GRID
        if ev <= 0.5
    )
    assert safe >= marg * 0.98 and safe > 0.025
    assert orbit.e_prior_weights(orbit.E_GRID).sum() == pytest.approx(1.0)


def test_grid_limits_are_calibrated_where_circular_ones_are_not() -> None:
    """Orbites allongées tirées au hasard : la borne à 95 % de la grille contient la vraie
    amplitude ; celle du modèle circulaire, non (63 % sur 60 essais, 98 % pour la grille)."""
    rng = np.random.default_rng(7)
    es, ws, idx = orbit.shape_grid(orbit.E_GRID)
    lp = np.log(orbit.e_prior_weights(orbit.E_GRID))[idx] - np.log(np.bincount(idx))[idx]
    ok_grid = ok_circ = 0
    n = 16
    for s in range(n):
        e, om = float(rng.uniform(0.2, 0.6)), float(rng.uniform(0, 360))
        per = float(np.exp(rng.uniform(np.log(5), np.log(300))))
        tc = REF + rng.uniform(0, per)
        phi = rng.uniform(0, 2 * np.pi)
        ep = _inject(e, om, (0.08 * np.cos(phi), 0.08 * np.sin(phi)), per, tc, seed=100 + s)
        grid = orbit.edge_on_shape_fits(ep, REF, per, tc, es, ws)
        circ = orbit.edge_on_shape_fits(ep, REF, per, tc, np.zeros(1), np.full(1, 90.0))
        ok_grid += orbit.amplitude_posterior(grid, lp).up95 >= 0.08
        ok_circ += orbit.amplitude_posterior(circ, np.zeros(1)).up95 >= 0.08
    assert ok_grid >= n - 1 and ok_circ < ok_grid
