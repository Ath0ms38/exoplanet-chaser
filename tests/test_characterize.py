from __future__ import annotations

import numpy as np
import pytest

from exohunter.characterize import fit
from exohunter.characterize.stellar import StellarParams
from tests.synth import T_START, thresholds

SUN = StellarParams(5772.0, 4.44, 0.0, 1.0, 0.02, 1.0, 0.03)


def test_stellar_params_from_row() -> None:
    row = {
        "teff_gspphot": 5772.0,
        "logg_gspphot": 4.44,
        "mh_gspphot": None,
        "radius_flame": 1.0,
        "radius_flame_lower": 0.98,
        "radius_flame_upper": 1.02,
        "mass_flame": float("nan"),
    }
    s = StellarParams.from_row(row)
    assert s.mh is None and s.mass is None and s.radius_err == pytest.approx(0.02)
    assert s.density is None
    rho, err = SUN.density  # type: ignore[misc]
    assert rho == pytest.approx(1.41, rel=0.01)
    assert err > 0


def test_fit_recovers_injected_planet() -> None:
    period, t0, rp, b, rho = 3.0, T_START + 1.0, 0.1, 0.2, 1.41
    t = np.arange(T_START, T_START + 27.0, 10.0 / 1440)
    model = fit.TransitModel(t, 10.0 / 1440)
    true = np.array([t0, period, rp, b, np.log10(rho), 0.4, 0.35])
    clean = model.flux(true)
    assert clean is not None
    rng = np.random.default_rng(2)
    flux = clean + rng.normal(0, 5e-4, len(t))
    th = thresholds("characterize", mcmc_walkers=24, mcmc_steps=600, mcmc_burn=300)
    post = fit.fit_transit(
        t, flux, np.full_like(t, 5e-4), 10.0 / 1440, period, t0, 0.12, 0.01, th, 1.4
    )
    vals = fit.as_dict(fit.derived(post, SUN, 0.3))
    assert vals["rp"].value == pytest.approx(rp, rel=0.05)
    assert vals["period"].value == pytest.approx(period, abs=1e-3)
    assert vals["Rp_rearth"].value == pytest.approx(rp * 109.1, rel=0.08)
    true_t14 = float(fit.t14_hours(period, rp, b, fit.a_over_rs(rho, period)))
    assert vals["t14"].unit == "h"
    assert vals["t14"].value == pytest.approx(true_t14, rel=0.05)
    assert 0.1 < vals["acceptance"].value < 0.9  # type: ignore[operator]
    # Reproducible: same seed → same chain.
    post2 = fit.fit_transit(
        t, flux, np.full_like(t, 5e-4), 10.0 / 1440, period, t0, 0.12, 0.01, th, 1.4
    )
    assert np.array_equal(post.samples["rp"], post2.samples["rp"])


def test_physical_checks() -> None:
    th = thresholds("characterize")
    big = {"Rp_rjup": fit.Value("Rp_rjup", 3.0, "Rjup", 0.2, 0.2)}
    assert fit.rp_too_large(big, th).verdict == "fail"
    ok = {"Rp_rjup": fit.Value("Rp_rjup", 1.0, "Rjup", 0.1, 0.1)}
    assert fit.rp_too_large(ok, th).verdict == "pass"
    assert fit.rp_too_large({}, th).verdict == "inconclusive"
    dens = {"rho_star_fit": fit.Value("rho_star_fit", 0.2, "g/cm3", 0.05, 0.05)}
    assert fit.density_mismatch(dens, SUN, th).verdict == "fail"
    assert fit.period_alias(6.0, 3.0, th).verdict == "fail"
    assert fit.period_alias(3.0, 3.0, th).verdict == "pass"
    assert fit.period_alias(3.0, 4.1, th).verdict == "inconclusive"
    assert fit.mass_limit(None) == []
    assert fit.mass_limit(0.001)[0].value == pytest.approx(1.0476, rel=1e-3)


def test_t14_matches_analytic_value() -> None:
    # P = 3 d, k = 0.1, b = 0, a/R* = 10: T14 = P/π · arcsin(1.1/10) in hours.
    expected = 3.0 / np.pi * np.arcsin(0.11) * 24.0
    assert fit.t14_hours(3.0, 0.1, 0.0, 10.0) == pytest.approx(expected, rel=1e-12)
    # Larger impact parameter → shorter transit; no transit if b > 1 + k.
    assert fit.t14_hours(3.0, 0.1, 0.8, 10.0) < expected
    assert np.isnan(fit.t14_hours(3.0, 0.1, 1.2, 10.0))
