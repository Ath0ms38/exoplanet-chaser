"""Contrôle 2 : les orbites astrométriques publiées par Gaia DR4 se retrouvent sur les mesures
par époque, avec P, e et Tp fixés. Détermine aussi l'origine des temps de `t_periastron`."""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor

import numpy as np
from check1_single_stars import astrometry
from common import adql

from exohunter.vet_gaia import orbit

QUERY = (
    "SELECT TOP {n} n.source_id, n.period, n.eccentricity, n.t_periastron, n.a_thiele_innes, "
    "n.b_thiele_innes, n.f_thiele_innes, n.g_thiele_innes, n.a_thiele_innes_error, "
    "n.semi_major_axis, n.semi_major_axis_error, n.significance, g.phot_g_mean_mag, g.ref_epoch "
    "FROM gaiadr4.nss_two_body_orbit AS n JOIN gaiadr4.gaia_source AS g ON g.source_id = n.source_id "
    "WHERE n.solution_type = 'Orbital' AND n.period BETWEEN 100 AND 1000 "
    "AND n.semi_major_axis BETWEEN {lo} AND {hi} AND n.significance > 20 "
    "AND g.phot_g_mean_mag BETWEEN 10 AND 14 ORDER BY n.source_id"
)
ORIGINS = {
    "J2017.5 (époque DR4)": 2017.5,
    "J2016.0 (DR3)": 2016.0,
    "J2010.0 (zéro des temps)": 2010.0,
}


def main() -> None:
    sample = []
    for lo, hi in [(0.05, 0.1), (0.1, 0.3), (0.3, 1.0)]:
        sample += list(adql(QUERY.format(n=5, lo=lo, hi=hi), "study_check2_nss"))
    ids = [int(r["source_id"]) for r in sample]
    with ThreadPoolExecutor(3) as ex:
        eps = dict(zip(ids, ex.map(astrometry, ids), strict=True))
    print(
        "| source_id | G | P (j) | e | a₀ DR4 (mas) | a₀ refit (mas) | Δχ² | origine retenue | Δχ² autres origines |"
    )
    print("|---|---|---|---|---|---|---|---|---|")
    for r in sample:
        sid = int(r["source_id"])
        ep = eps[sid]
        ref = orbit.year_to_jd(float(r["ref_epoch"]))
        per, e = float(r["period"]), float(r["eccentricity"])
        fits = {}
        for label, year in ORIGINS.items():
            tp = orbit.year_to_jd(year) + float(r["t_periastron"])
            fits[label] = orbit.fit_orbit(ep, ref, orbit.thiele_innes_columns(ep, per, e, tp))
        best = max(fits, key=lambda k: fits[k].delta_chi2)
        a, b, f, g = fits[best].orbit_coef
        others = ", ".join(f"{fits[k].delta_chi2:.0f}" for k in ORIGINS if k != best)
        print(
            f"| {sid} | {float(r['phot_g_mean_mag']):.2f} | {per:.1f} | {e:.2f} | "
            f"{float(r['semi_major_axis']):.3f} ± {float(r['semi_major_axis_error']):.3f} | "
            f"{orbit.thiele_innes_semi_major(a, b, f, g):.3f} | {fits[best].delta_chi2:.0f} | {best} | {others} |"
        )
        dr4 = np.array([float(r[f"{k}_thiele_innes"]) for k in "abfg"])
        print(
            f"|   | coefficients A,B,F,G DR4 {np.round(dr4, 3).tolist()} | refit {np.round([a, b, f, g], 3).tolist()} |||||||"
        )


if __name__ == "__main__":
    main()
