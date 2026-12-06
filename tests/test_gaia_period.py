from __future__ import annotations

import numpy as np
import pytest

from exohunter.gaia_period import bls_period_check


def synthetic(period: float, n: int = 200, seed: int = 42) -> tuple[np.ndarray, np.ndarray]:
    rng = np.random.default_rng(seed)
    t = np.sort(rng.uniform(2456870.0, 2458870.0, n))  # ~5,5 ans, échantillonnage irrégulier
    duration, t0, depth = 0.15, 2457000.3, 0.02
    phase = ((t - t0 + 0.5 * period) % period) - 0.5 * period
    flux = 1.0 - depth * (np.abs(phase) < duration / 2)
    mag = 12.0 - 2.5 * np.log10(flux) + rng.normal(0, 0.001, n)
    return t, mag


def test_recovers_period_within_tolerance() -> None:
    t, mag = synthetic(3.21)
    res = bls_period_check(t, mag, 3.21 * 1.003, 0.01, 20000, [0.05, 0.1, 0.15, 0.2])
    assert res.best_period == pytest.approx(3.21, rel=1e-4)
    assert res.n_in_transit >= 3
    assert res.rel_diff == pytest.approx(0.003, rel=0.05)


def test_rejects_too_few_points() -> None:
    t, mag = synthetic(3.0, n=5)
    with pytest.raises(ValueError):
        bls_period_check(t, mag, 3.0, 0.01, 100, [0.1])


def test_rejects_bad_period() -> None:
    t, mag = synthetic(3.0)
    with pytest.raises(ValueError):
        bls_period_check(t, mag, -1.0, 0.01, 100, [0.1])
