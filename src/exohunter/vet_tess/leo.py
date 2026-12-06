"""Optional wrapper around LEO-Vetter (Kunimoto et al. 2025, AJ 170, 280; GPL-3.0 licence).

The package is installed only with the `vetting` extra. Without it, the test is not_applicable.
Only the flux-based tests are used (the pixel tests need transit-diffImage).
"""

from __future__ import annotations

from typing import Any

import numpy as np

from exohunter.detect.lightcurve import Prepared
from exohunter.vetting import TestResult, Value, inconclusive, not_applicable

MODULE = "vet_tess"
KEPT = [
    "MES",
    "SHP",
    "CHI",
    "DMM",
    "sig_pri",
    "sig_sec",
    "sig_ter",
    "sig_pos",
    "Fred",
    "transit_b",
    "transit_RpRs",
    "Rp",
]


def available() -> bool:
    try:
        import leo_vetter.main  # noqa: F401
    except Exception:
        return False
    return True


def run(
    prepared: Prepared,
    tic_id: int,
    period: float,
    t0: float,
    duration: float,
    star: dict[str, float] | None,
) -> list[TestResult]:
    if not available():
        reason = "LEO-Vetter not installed (uv sync --extra vetting)"
        return [
            not_applicable(MODULE, "leo_false_alarm", reason),
            not_applicable(MODULE, "leo_false_positive", reason),
        ]
    if star is None or any(not np.isfinite(v) for v in star.values()):
        reason = "incomplete stellar parameters"
        return [
            inconclusive(MODULE, "leo_false_alarm", reason),
            inconclusive(MODULE, "leo_false_positive", reason),
        ]
    from leo_vetter.main import TCELightCurve
    from leo_vetter.thresholds import check_thresholds

    tlc = TCELightCurve(
        tic_id, prepared.time, prepared.raw, prepared.flux, prepared.flux_err, period, t0, duration
    )
    tlc.compute_flux_metrics(star, verbose=False)
    metrics: dict[str, Any] = dict(tlc.metrics)
    values = [Value(k, float(metrics[k])) for k in KEPT if k in metrics and np.isscalar(metrics[k])]
    fa = bool(check_thresholds(metrics, "FA"))
    fp = bool(check_thresholds(metrics, "FP"))
    return [
        TestResult("leo_false_alarm", MODULE, values, "fail" if fa else "pass"),
        TestResult("leo_false_positive", MODULE, [], "fail" if fp else "pass"),
    ]
