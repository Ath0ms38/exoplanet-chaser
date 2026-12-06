"""Périodogramme astrométrique : Δχ² d'une orbite circulaire libre (4 coefficients de
Thiele-Innes) en fonction de la période, sur les mesures par époque d'une source DR4."""

from __future__ import annotations

import sys

import numpy as np
from check1_single_stars import astrometry
from common import adql

from exohunter.vet_gaia import orbit


def periodogram(
    sid: int, pmin: float = 2.0, pmax: float = 3000.0, n: int = 4000
) -> tuple[np.ndarray, np.ndarray, orbit.AstroEpochs, float]:
    ep = astrometry(sid)
    r = adql(
        f"SELECT ref_epoch FROM gaiadr4.gaia_source WHERE source_id = {sid}", "study_ref_epoch"
    )
    ref = orbit.year_to_jd(float(r["ref_epoch"][0]))
    periods = np.exp(np.linspace(np.log(pmin), np.log(pmax), n))
    d = np.array(
        [
            orbit.fit_orbit(ep, ref, orbit.thiele_innes_columns(ep, p, 0.0, ref)).delta_chi2
            for p in periods
        ]
    )
    return periods, d, ep, ref


def main(ids: list[int]) -> None:
    for sid in ids:
        periods, d, ep, ref = periodogram(sid)
        order = np.argsort(d)[::-1]
        peaks: list[int] = []
        for i in order:
            if all(abs(np.log(periods[i] / periods[j])) > 0.05 for j in peaks):
                peaks.append(int(i))
            if len(peaks) == 5:
                break
        span = ep.t_bjd.max() - ep.t_bjd.min()
        print(f"== {sid} : {len(ep.w)} époques sur {span:.0f} j ; Δχ² médian {np.median(d):.1f}")
        for i in peaks:
            res = orbit.fit_orbit(ep, ref, orbit.thiele_innes_columns(ep, periods[i], 0.0, ref))
            a, b, f, g = res.orbit_coef
            print(
                f"   P = {periods[i]:8.1f} j  Δχ² = {d[i]:5.1f}  a₀ = {orbit.thiele_innes_semi_major(a, b, f, g):.3f} mas  (χ²_réd modèle complet {res.noise_scale**2:.2f}, {res.n_used}/{res.n_total} mesures)"
            )


if __name__ == "__main__":
    main([int(x) for x in sys.argv[1:]])
