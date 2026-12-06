"""Table des caractéristiques à partir des métriques les plus récentes (vue metrics_latest)."""

from __future__ import annotations

from collections.abc import Sequence

import duckdb
import numpy as np
import numpy.typing as npt

VERDICT_CODE = {"pass": 1.0, "fail": 0.0, "inconclusive": 0.5}

# Liste figée : le modèle ne dépend que de ces colonnes (absentes → NaN, gérées nativement).
FEATURES = [
    "guided_search.snr",
    "guided_search.depth",
    "guided_search.n_transits",
    "guided_search.duration",
    "guided_search.verdict",
    "tls_search.sde",
    "odd_even.sigma",
    "odd_even.verdict",
    "secondary_eclipse.sigma",
    "secondary_eclipse.verdict",
    "v_shape.ingress_ratio",
    "v_shape.verdict",
    "centroid_offset.offset_arcsec",
    "centroid_offset.sigma",
    "centroid_offset.verdict",
    "leo_false_alarm.verdict",
    "leo_false_positive.verdict",
    "triceratops.FPP",
    "static_indicators.ruwe",
    "static_indicators.ipd_frac_multi_peak",
    "static_indicators.verdict",
    "rv_fold.verdict",
    "photocenter_fold.sigma",
    "photocenter_fold.verdict",
    "chromatic.sigma_bp_rp",
    "chromatic.verdict",
    "neighbours.contamination",
    "neighbours.n_can_mimic",
    "transit_fit.Rp_rearth",
    "transit_fit.b",
    "transit_fit.Teq",
    "density_mismatch.sigma",
    "rp_too_large.verdict",
]


def feature_matrix(
    con: duckdb.DuckDBPyConnection, cand_ids: Sequence[str], features: Sequence[str] = FEATURES
) -> npt.NDArray[np.float64]:
    x = np.full((len(cand_ids), len(features)), np.nan)
    if not cand_ids:
        return x
    index = {c: i for i, c in enumerate(cand_ids)}
    col = {f: j for j, f in enumerate(features)}
    placeholders = ", ".join("?" for _ in cand_ids)
    rows = con.execute(
        f"SELECT cand_id, test, name, value, verdict FROM metrics_latest WHERE cand_id IN ({placeholders})",
        list(cand_ids),
    ).fetchall()
    for cand, test, name, value, verdict in rows:
        key = f"{test}.{name}"
        if key not in col:
            continue
        v = VERDICT_CODE.get(verdict) if name == "verdict" else value
        if v is not None:
            x[index[cand], col[key]] = float(v)
    return x
