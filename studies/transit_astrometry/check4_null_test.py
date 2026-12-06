"""Check 4: false alarms. The same fit with randomly drawn periods and transit times should only
rarely give large Δχ² (χ² law with 2 degrees of freedom if the noise is well described), and the
real ephemerides of the detections should stand out from this distribution."""

from __future__ import annotations

import math

import numpy as np
from check1_single_stars import IDS, astrometry
from common import adql
from scipy.stats import chi2

from exohunter.vet_gaia import orbit

N_RANDOM = 400
DETECTIONS = {  # DR4 source: name (period, transit time from the exoplanet.eu ephemerides)
    1867491607542113536: "TOI-1278 b",
    2123995644386597888: "TOI-7019 b",
}


def random_trials(ep: orbit.AstroEpochs, ref: float, rng: np.random.Generator) -> np.ndarray:
    out = np.empty(N_RANDOM)
    t_mid = float(np.median(ep.t_bjd))
    for k in range(N_RANDOM):
        per = float(np.exp(rng.uniform(math.log(5.0), math.log(1000.0))))
        tc = t_mid + rng.uniform(0, per)
        tp = orbit.t_peri_from_transit(tc, per, 0.0, 90.0)
        cols = orbit.edge_on_columns(ep, orbit.edge_on_shape(ep.t_bjd, per, 0.0, tp, 90.0))
        out[k] = orbit.fit_orbit(ep, ref, cols).delta_chi2
    return out


def main() -> None:
    rng = np.random.default_rng(20261206)
    ids = [*IDS, *DETECTIONS]
    cat = adql(
        "SELECT source_id, ref_epoch FROM gaiadr4.gaia_source WHERE source_id IN ("
        + ", ".join(map(str, ids))
        + ")",
        "study_check4_ref",
    )
    ref = {int(r["source_id"]): orbit.year_to_jd(float(r["ref_epoch"])) for r in cat}
    pooled = []
    print("| source | N | Δχ² > 9.21 (expected 1 %) | Δχ² > 13.8 (expected 0.1 %) | Δχ² max |")
    print("|---|---|---|---|---|")
    for sid in ids:
        ep = astrometry(sid)
        d = random_trials(ep, ref[sid], rng)
        pooled.append(d)
        name = DETECTIONS.get(sid, str(sid))
        print(
            f"| {name} | {N_RANDOM} | {np.mean(d > 9.21):.1%} | {np.mean(d > 13.8):.2%} | {d.max():.1f} |"
        )
    allv = np.concatenate(pooled)
    print(
        f"\nPooled: {len(allv)} trials; Δχ² > 9.21: {np.mean(allv > 9.21):.2%} "
        f"(χ² law: {chi2.sf(9.21, 2):.2%}); > 13.8: {np.mean(allv > 13.8):.3%} "
        f"(χ² law: {chi2.sf(13.8, 2):.3%}); > 21.9: {np.mean(allv > 21.9):.3%}"
    )


if __name__ == "__main__":
    main()
