from __future__ import annotations

import numpy as np
import pytest

from exohunter.combine.model import reliability, train, venn_abers
from exohunter.verdict import decide
from tests.synth import thresholds


def test_venn_abers_interval_brackets_and_shrinks() -> None:
    rng = np.random.default_rng(0)
    s = rng.uniform(0, 1, 400)
    y = (rng.uniform(0, 1, 400) < s).astype(float)
    p0, p1 = venn_abers(s, y, np.array([0.1, 0.5, 0.9]))
    assert np.all(p0 <= p1)
    assert np.all(p1 - p0 < 0.05)
    assert p0[2] > p0[0]
    small0, small1 = venn_abers(s[:20], y[:20], np.array([0.5]))
    assert (small1 - small0)[0] > (p1 - p0)[1]


def test_train_groups_disjoint_and_separates() -> None:
    rng = np.random.default_rng(1)
    n = 600
    y = rng.integers(0, 2, n).astype(float)
    x = np.column_stack([y + rng.normal(0, 0.7, n), rng.normal(0, 1, n)])
    x[rng.uniform(size=n) < 0.2, 1] = np.nan
    groups = [f"star{i // 2}" for i in range(n)]  # two candidates per star
    m = train(x, y, groups, ["a", "b"], 0.25, 0.25, seed=3)
    assert m.report["groups_disjoint"] is True
    assert m.report["auc"] > 0.7  # theoretical optimum ≈ 0.84 (d′ = 1.43)
    p, lo, hi = m.predict(x[:5])
    assert np.all((lo <= hi) & (p >= 0) & (p <= 1))
    m2 = train(x, y, groups, ["a", "b"], 0.25, 0.25, seed=3)
    assert m2.version == m.version
    with pytest.raises(ValueError, match="both classes"):
        train(x, np.zeros(n), groups, ["a", "b"], 0.25, 0.25, seed=3)


def test_reliability_bins() -> None:
    rows = reliability(np.array([0.05, 0.05, 0.95, 1.0]), np.array([0.0, 0.0, 1.0, 1.0]))
    assert [r["n"] for r in rows] == [2.0, 2.0]


def test_verdict_rule() -> None:
    th = thresholds("verdict")
    ok = {
        "odd_even": ("pass", "m1"),
        "secondary_eclipse": ("pass", "m2"),
        "guided_search": ("pass", "m3"),
    }
    assert decide(ok, None, th).status == "a_suivre"
    d = decide(ok, (0.9, 0.85, 0.95), th)
    assert d.status == "candidat_robuste" and set(d.justifying) == {"m1", "m2"}
    bad = {**ok, "centroid_offset": ("fail", "m9")}
    d = decide(bad, (0.9, 0.85, 0.95), th)
    assert d.status == "faux_positif_probable" and d.justifying == ["m9"]
    assert decide(ok, (0.1, 0.05, 0.2), th).status == "faux_positif_probable"
    assert decide(ok, (0.5, 0.3, 0.7), th).status == "a_suivre"
    nodet = {"guided_search": ("fail", "g"), "monotransit": ("inconclusive", "m")}
    assert decide(nodet, None, th).status == "non_detecte_tess"
    mono_ok = {"guided_search": ("fail", "g"), "monotransit": ("pass", "m")}
    assert decide(mono_ok, None, th).status == "a_suivre"
