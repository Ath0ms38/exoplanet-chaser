from __future__ import annotations

from dataclasses import replace

import numpy as np
import pytest
from astropy.table import Table

from exohunter.config import load_settings
from exohunter.detect.lightcurve import in_transit
from exohunter.validate import synthetic_astrometry
from exohunter.vet_gaia import epochs as gep
from exohunter.vet_gaia import tests as gt
from tests.conftest import ROOT
from tests.synth import thresholds

ZP = 2455197.5
P, T0, DUR = 2.0, 2457000.3, 0.15


def test_companion_mass_jupiter_sun() -> None:
    # Jupiter : K ≈ 12,5 m/s autour du Soleil, P = 4332,6 j → ≈ 9,5e-4 M☉.
    m = gt.companion_mass(4332.6, 0.01247, 1.0)
    assert m == pytest.approx(9.55e-4, rel=0.02)


def test_companion_mass_exact_function_for_heavy_companion() -> None:
    # Pour un compagnon massif, la fonction de masse exacte diffère de l'approximation M_c ≪ M_*.
    p, m_star, mc = 3.0, 1.0, 0.5
    g, msun, day = 6.674_30e-11, 1.988_409_87e30, 86400.0
    k = (2 * np.pi * g / (p * day)) ** (1 / 3) * mc * msun / ((m_star + mc) * msun) ** (2 / 3) / 1e3
    assert gt.companion_mass(p, k, m_star) == pytest.approx(mc, rel=1e-6)


def _rv(n: int, k: float, sigma: float = 0.5, seed: int = 0) -> gep.RvEpochs:
    rng = np.random.default_rng(seed)
    t = np.sort(rng.uniform(2457000, 2458800, n))
    v = 20 - k * np.sin(2 * np.pi * (t - T0) / P) + rng.normal(0, sigma, n)
    return gep.RvEpochs(t, v, np.full(n, sigma), n)


def test_rv_fold_domain_and_verdicts() -> None:
    th = thresholds("vet_gaia")
    assert gt.rv_fold(_rv(2, 30.0), P, T0, 1.0, th).verdict == "not_applicable"
    assert gt.rv_fold(_rv(15, 30.0), P, T0, 1.0, th).verdict == "fail"  # binaire
    assert gt.rv_fold(_rv(15, 0.0, sigma=0.3), P, T0, 1.0, th).verdict == "pass"
    assert gt.rv_fold(_rv(15, 0.0), P, T0, None, th).verdict == "inconclusive"


def _astro(shift: float, seed: int = 3) -> gep.AstroEpochs:
    rng = np.random.default_rng(seed)
    base = synthetic_astrometry(rng, 300, 0.2)
    intr = in_transit(base.t_bjd, P, T0, DUR)
    w = base.w + intr * shift * np.sin(base.theta + 0.7)
    return replace(base, w=w)


def test_photocenter_fold() -> None:
    th = thresholds("vet_gaia", photocenter_n_permutations=1000)
    assert gt.photocenter_fold(_astro(0.0), P, T0, DUR, th).verdict == "pass"
    res = gt.photocenter_fold(_astro(1.5), P, T0, DUR, th)
    assert res.verdict == "fail"
    shift = next(v for v in res.values if v.name == "shift")
    assert shift.value == pytest.approx(1.5, rel=0.3)
    few = _astro(0.0)
    few = replace(
        few,
        t_bjd=few.t_bjd[:20],
        w=few.w[:20],
        w_err=few.w_err[:20],
        theta=few.theta[:20],
        parallax_factor=few.parallax_factor[:20],
    )
    assert gt.photocenter_fold(few, P, T0, 0.01, th).verdict == "not_applicable"
    with pytest.raises(ValueError, match="photocenter_n_permutations"):
        gt.photocenter_fold(
            _astro(0.0), P, T0, DUR, thresholds("vet_gaia", photocenter_n_permutations=300)
        )


def _band(depth: float, seed: int, n: int = 600) -> tuple[np.ndarray, np.ndarray]:
    rng = np.random.default_rng(seed)
    t = np.sort(rng.uniform(2457000, 2458800, n))
    flux = 1 - depth * in_transit(t, P, T0, DUR) + rng.normal(0, 0.001, n)
    return t, 12 - 2.5 * np.log10(flux)


def test_chromatic() -> None:
    th = thresholds("vet_gaia")
    same = {"G": _band(0.01, 1), "BP": _band(0.01, 2), "RP": _band(0.01, 3)}
    assert gt.chromatic(same, P, T0, DUR, th).verdict == "pass"
    diff = {"G": _band(0.01, 1), "BP": _band(0.02, 2), "RP": _band(0.005, 3)}
    assert gt.chromatic(diff, P, T0, DUR, th).verdict == "fail"
    few = {"BP": _band(0.01, 2, n=30), "RP": _band(0.01, 3, n=30)}
    assert gt.chromatic(few, P, T0, DUR, th).verdict == "not_applicable"


def test_neighbours() -> None:
    th = thresholds("vet_gaia")
    assert gt.neighbours(10.0, [], 0.01, th).verdict == "pass"
    bright = [gt.NeighbourRow(1, 12.0, 12.0)]  # 2 mag plus faible : peut produire 1 %
    res = gt.neighbours(10.0, bright, 0.01, th)
    assert res.verdict == "inconclusive"
    assert next(v for v in res.values if v.name == "n_can_mimic").value == 1
    faint = [gt.NeighbourRow(1, 30.0, 17.5)]  # trop faible pour 1 %
    assert gt.neighbours(10.0, faint, 0.01, th).verdict == "pass"


def test_static_indicators() -> None:
    th = thresholds("vet_gaia")
    assert (
        gt.static_indicators({"ruwe": 1.0, "ipd_frac_multi_peak": 0.0}, [], 2.0, th).verdict
        == "pass"
    )
    assert gt.static_indicators({"ruwe": 3.0}, [], 2.0, th).verdict == "inconclusive"
    assert (
        gt.static_indicators({"ruwe": 1.0}, [4.001], 2.0, th).verdict == "fail"
    )  # orbite NSS à 2P


def test_parse_datalink_astrometry_and_rv() -> None:
    s = load_settings(ROOT)
    n = 4
    t_ns = np.array(
        [[(100.0 + i) * 86400e9 + k * 4.4e9 for k in range(10)] for i in range(n)], dtype=np.int64
    )
    table = Table(
        {
            "obs_time_tcb": t_ns,
            "obs_time_bary_corr": np.full(n, 1e11, dtype=np.float32),
            "centroid_pos_al": np.tile(np.arange(10, dtype=float), (n, 1)),
            "centroid_pos_error_al": np.ones((n, 10), dtype=np.float32),
            "scan_pos_angle": np.full((n, 10), 30.0),
            "parallax_factor_al": np.linspace(-1, 1, n).astype(np.float32),
            "used_by_agis_al": np.tile([False] + [True] * 9, (n, 1)),
            "ra0": np.full(n, 150.0),
            "dec0": np.full(n, 20.0),
        }
    )
    ep = gep.astrometry_epochs(table, s, ZP)
    assert len(ep.w) == n
    assert ep.w[0] == pytest.approx(5.0)  # moyenne des CCD utilisés 1..9
    assert ep.theta[0] == pytest.approx(np.radians(30.0))
    assert ep.t_bjd[0] - ZP == pytest.approx(100.0 + 20e9 / 86400e9 + 1e11 / 86400e9, abs=1e-3)

    rv = Table(
        {
            "obs_time_rv": [10.0, 11.0, 12.0],
            "radial_velocity": [1.0, 2.0, np.nan],
            "radial_velocity_error": [0.5, 0.5, 0.5],
            "rv_validity_flag": [True, False, True],
        }
    )
    r = gep.rv_epochs(rv, s, ZP)
    assert len(r.rv) == 1 and r.n_total == 3
