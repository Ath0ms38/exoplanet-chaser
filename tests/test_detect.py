from __future__ import annotations

import numpy as np

from exohunter.detect import lightcurve as lcmod
from exohunter.detect import search
from tests.synth import T_START, lightcurve


def test_detrend_keeps_transit_depth() -> None:
    lc = lightcurve()
    mask = lcmod.in_transit(lc.time, 3.0, T_START + 1.0, 1.5 * 0.12)
    prep = lcmod.detrend([lc], lcmod.window_length(0.12, 0.5, 3.0), mask)
    depth, err, snr, _ = search.box_stats(prep.time, prep.flux, 3.0, T_START + 1.0, 0.12)
    assert abs(depth - 0.004) < 4 * err
    assert snr > 20


def test_guided_search_finds_period_from_alias() -> None:
    lc = lightcurve(period=3.0)
    prep = lcmod.detrend([lc], 0.5)
    # La période d'entrée vaut le double de la vraie : l'alias × 0,5 doit gagner.
    dets = search.guided_search(
        prep.time, prep.flux, prep.flux_err, 6.0, 0.12, [0.5, 1.0, 2.0], 0.01, 1500
    )
    best = search.best(dets)
    assert best is not None
    assert best.alias_factor == 0.5
    assert abs(best.period - 3.0) < 3e-3
    assert best.n_transits >= 15


def test_mono_search_finds_single_event() -> None:
    lc = lightcurve(period=1000.0, t0=T_START + 20.0, duration=0.3, depth=0.003, trend=False)
    mono = search.mono_search(lc.time, lc.flux, [0.1, 0.3])
    assert abs(mono.t0 - (T_START + 20.0)) < 0.1
    assert mono.snr > 10


def test_bls_full_search() -> None:
    lc = lightcurve(period=2.2, t0=T_START + 0.7, duration=0.1, depth=0.005, trend=False)
    tb, fb, eb = lc.time, lc.flux, lc.flux_err
    det = search.bls_full_search(tb, fb, eb, p_min=0.8, n_periods=8000)
    assert abs(det.period - 2.2) / 2.2 < 0.01 or abs(det.period - 4.4) / 4.4 < 0.01


def test_phase_helpers() -> None:
    t = np.array([0.0, 0.5, 1.0, 2.9])
    assert np.allclose(lcmod.phase(t, 1.0, 0.0), [0.0, -0.5, 0.0, -0.1])
    assert lcmod.epoch_index(t, 1.0, 0.0).tolist() == [0, 0, 1, 3]


def test_full_search_overrides_aliased_input_period() -> None:
    """Cas réel (HAT-P-25) : période Gaia 0,659 j, vraie période TESS 3,653 j."""
    from exohunter.pipeline import Eph, reconcile
    from exohunter.vetting import TestResult, Value
    from tests.synth import thresholds

    th = thresholds("detect")
    guided = Eph(0.33192, 1.0, 0.03, 0.01, "tess")
    results = [TestResult("guided_search", "detect", [Value("snr", 39.0)], "pass")]
    full = search.Detection("tls", 3.65278, 2.0, 0.12, 0.018, 0.0, 120.0, 30, None, 199.3)
    eph = reconcile(results, guided, full, th)
    assert eph is not None and eph.source == "tess_full" and eph.period == 3.65278
    assert results[0].verdict == "inconclusive" and "alias" in results[0].notes
    # Accord à un facteur 3 près (TOI-3682) : la recherche guidée est gardée.
    ok = [TestResult("guided_search", "detect", [], "pass")]
    g = Eph(3.34628, 1.0, 0.1, 0.005, "tess")
    assert (
        reconcile(
            ok, g, search.Detection("tls", 3.34625, 1.0, 0.1, 0.005, 0.0, 80.0, 20, None, 124.4), th
        )
        is g
    )
    assert ok[0].verdict == "pass"
    # Recherche complète non significative : rien ne change.
    weak = search.Detection("tls", 7.0, 1.0, 0.1, 0.001, 0.0, 5.0, 3, None, 6.0)
    assert reconcile(ok, g, weak, th) is g
