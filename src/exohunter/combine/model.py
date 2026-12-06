"""Gradient boosting + calibration isotone + intervalles de Venn-Abers (prédicteur conforme).

Découpage par étoile (GroupShuffleSplit) : un même système n'apparaît jamais à la fois dans
l'apprentissage, la calibration et le test.
"""

from __future__ import annotations

import hashlib
import itertools
import json
from collections.abc import Sequence
from dataclasses import dataclass, field
from typing import Any

import numpy as np
import numpy.typing as npt
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.isotonic import IsotonicRegression
from sklearn.metrics import brier_score_loss, roc_auc_score
from sklearn.model_selection import GroupShuffleSplit

FloatArray = npt.NDArray[np.float64]


def venn_abers(
    cal_scores: FloatArray, cal_labels: FloatArray, scores: FloatArray
) -> tuple[FloatArray, FloatArray]:
    """Prédicteur de Venn-Abers inductif : (p0, p1) pour chaque score (Vovk & Petej 2014)."""
    p0 = np.empty(len(scores))
    p1 = np.empty(len(scores))
    for i, s in enumerate(scores):
        for label, out in ((0.0, p0), (1.0, p1)):
            iso = IsotonicRegression(y_min=0.0, y_max=1.0, out_of_bounds="clip")
            iso.fit(np.append(cal_scores, s), np.append(cal_labels, label))
            out[i] = float(iso.predict([s])[0])
    return p0, p1


@dataclass
class TrainedModel:
    clf: Any
    iso: IsotonicRegression
    cal_scores: FloatArray
    cal_labels: FloatArray
    features: list[str]
    version: str
    report: dict[str, Any] = field(default_factory=dict)

    def predict(self, x: FloatArray) -> tuple[FloatArray, FloatArray, FloatArray]:
        """(p_planète calibrée, borne basse, borne haute)."""
        s = self.clf.predict_proba(x)[:, 1]
        p = np.asarray(self.iso.predict(s), dtype=np.float64)
        p0, p1 = venn_abers(self.cal_scores, self.cal_labels, s)
        return p, np.minimum(p0, p1), np.maximum(p0, p1)


def reliability(p: FloatArray, y: FloatArray, n_bins: int = 10) -> list[dict[str, float]]:
    bins = np.linspace(0, 1, n_bins + 1)
    out = []
    for lo, hi in itertools.pairwise(bins):
        sel = (p >= lo) & (p < hi if hi < 1 else p <= hi)
        if sel.any():
            out.append(
                {
                    "p_mean": float(p[sel].mean()),
                    "frac_pos": float(y[sel].mean()),
                    "n": float(sel.sum()),
                }
            )
    return out


def train(
    x: FloatArray,
    y: FloatArray,
    groups: Sequence[str],
    features: Sequence[str],
    test_fraction: float,
    calibration_fraction: float,
    seed: int,
) -> TrainedModel:
    if len(set(y.tolist())) < 2:
        raise ValueError("Il faut des exemples des deux classes (planètes et faux positifs)")
    g = np.asarray(groups)
    outer = GroupShuffleSplit(n_splits=1, test_size=test_fraction, random_state=seed)
    fit_idx, test_idx = next(outer.split(x, y, g))
    inner = GroupShuffleSplit(
        n_splits=1, test_size=calibration_fraction / (1 - test_fraction), random_state=seed + 1
    )
    tr_rel, cal_rel = next(inner.split(x[fit_idx], y[fit_idx], g[fit_idx]))
    tr_idx, cal_idx = fit_idx[tr_rel], fit_idx[cal_rel]
    clf = HistGradientBoostingClassifier(random_state=seed, max_iter=200, learning_rate=0.05)
    clf.fit(x[tr_idx], y[tr_idx])
    cal_s = clf.predict_proba(x[cal_idx])[:, 1]
    iso = IsotonicRegression(y_min=0.0, y_max=1.0, out_of_bounds="clip").fit(cal_s, y[cal_idx])
    digest = hashlib.sha256()
    digest.update(np.ascontiguousarray(np.nan_to_num(x, nan=-999.0)).tobytes())
    digest.update(np.ascontiguousarray(y).tobytes())
    digest.update(json.dumps([list(features), seed, test_fraction, calibration_fraction]).encode())
    model = TrainedModel(
        clf, iso, cal_s, y[cal_idx].astype(float), list(features), f"gb-{digest.hexdigest()[:10]}"
    )
    p, lo, hi = model.predict(x[test_idx])
    yt = y[test_idx]
    model.report = {
        "n_train": len(tr_idx),
        "n_calibration": len(cal_idx),
        "n_test": len(test_idx),
        "brier": float(brier_score_loss(yt, p)),
        "auc": float(roc_auc_score(yt, p)) if len(set(yt.tolist())) == 2 else None,
        "interval_width_mean": float(np.mean(hi - lo)),
        "reliability": reliability(p, yt),
        "groups_disjoint": bool(
            not (
                set(g[tr_idx]) & set(g[cal_idx])
                or set(g[tr_idx]) & set(g[test_idx])
                or set(g[cal_idx]) & set(g[test_idx])
            )
        ),
    }
    return model
