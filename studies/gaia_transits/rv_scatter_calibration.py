"""Calibration of the Gaia velocity-scatter check on confirmed planet hosts.

Hosts from the "known planets" group of Binnenfeld et al. 2026 (table tab:master_df_summary,
confirmed-system names: HAT-P, WASP, KELT, ...), same gaiadr4.all_source_rvs columns as
rv_scatter_check.py. A hot-Jupiter host has no close stellar companion: the fraction that shows
an "excess scatter" is the false-alarm rate of the check, to be compared by star type
(temperature, rotation) and by G_RVS magnitude.
"""

from __future__ import annotations

import math
import re
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "transit_astrometry"))
from common import CTX, adql

TEX = CTX.root / "data/raw/arxiv/2612.03385/aa62746-26.tex"
ROW = re.compile(r"^\s*\d+\s*&\s*(\d{15,19})\s*&\s*[\d.]+\s*&\s*([^\\&]+?)\s*\\\\", re.M)
CONFIRMED = re.compile(
    r"^(HAT-P|HATS|WASP|KELT|XO|TrES|Qatar|K2-|Kepler-|NGTS|CoRoT|WTS|OGLE|MASCARA|KPS|EPIC)"
)


def main() -> None:
    tex = TEX.read_text()
    block = tex[
        tex.index(r"\label{appendix_table_planets}") : tex.index(r"\section{Sources excluded")
    ]
    hosts = {int(s): n for s, n in ROW.findall(block) if CONFIRMED.match(n.strip())}
    print(f"confirmed planet hosts (survey names): {len(hosts)}")
    ids = ", ".join(map(str, hosts))
    t = adql(
        "SELECT source_id, rv_std_dev_robust, rv_mean_of_errors_robust, rv_nb_stat_transits_robust, "
        "rv_chisq_pvalue, rv_template_teff, rv_template_vsini, grvs_mag "
        f"FROM gaiadr4.all_source_rvs WHERE source_id IN ({ids})",
        "study_gaia362_rv_calib",
    )
    rows = []
    for r in t:
        n = int(r["rv_nb_stat_transits_robust"] or 0)
        sd, err, p = (
            float(r[k])
            for k in ("rv_std_dev_robust", "rv_mean_of_errors_robust", "rv_chisq_pvalue")
        )
        if n < 3 or not all(map(math.isfinite, (sd, err))):
            continue
        rows.append(
            (
                hosts[int(r["source_id"])],
                sd,
                err,
                sd / err,
                p,
                float(r["rv_template_teff"]),
                float(r["rv_template_vsini"]),
                float(r["grvs_mag"]),
            )
        )
    ratio = np.array([x[3] for x in rows])
    pval = np.array([x[4] for x in rows])
    teff = np.array([x[5] for x in rows])
    flag = (pval < 1e-3) & (ratio > 1.0)
    print(
        f"with ≥ 3 epochs: {len(rows)}; σ/error: median {np.median(ratio):.2f}, 90th percentile {np.percentile(ratio, 90):.2f}"
    )
    print(f'"excess scatter" (p < 0.001): {flag.sum()} / {len(rows)} = {flag.mean():.0%}')
    for lab, sel in (
        ("Teff < 6000 K", teff < 6000),
        ("6000–6500 K", (teff >= 6000) & (teff < 6500)),
        ("≥ 6500 K", teff >= 6500),
    ):
        if sel.any():
            print(
                f"  {lab:14s} N={sel.sum():3d} excess {flag[sel].mean():.0%}; median σ/error {np.median(ratio[sel]):.2f}, 90th percentile {np.percentile(ratio[sel], 90):.2f}"
            )
    print(
        "flagged examples:",
        ", ".join(f"{x[0]} (σ/err {x[3]:.1f}, Teff {x[5]:.0f})" for x in rows if x[4] < 1e-3)[:600],
    )


if __name__ == "__main__":
    main()
