"""Check 5: published masses (exoplanet.eu) of the transiting objects in the TOI survey, compared
with our masses and bounds (old circular model; mixture of orbit shapes; safe bound).

Only objects whose expected motion is not negligible compared with the measurement error count:
otherwise any upper bound trivially contains the published mass."""

from __future__ import annotations

import csv
import sys

import numpy as np
from common import CTX, eu_query
from survey_toi import EU_MATCH_ARCSEC, PERIOD_MATCH, num

from exohunter.registry.crossmatch import separation_arcsec
from exohunter.vet_gaia import orbit

QUERY = (
    "SELECT target_name, ra, dec, period, mass, mass_error_min, mass_error_max, eccentricity, "
    "mass_detection_type FROM exoplanet.epn_core WHERE mass IS NOT NULL AND period > 4 "
    "AND detection_type LIKE '%Primary Transit%'"
)
MIN_SNR = 0.5  # expected a₀ / measurement error


def main(csv_name: str) -> None:
    eu = eu_query(QUERY, "study_check5")
    with (CTX.root / "reports" / csv_name).open() as fh:
        rows = [r for r in csv.DictReader(fh) if r["status"] == "fitted"]
    out = []
    for r in rows:
        ra, dec, per = num(r["ra"]), num(r["dec"]), num(r["period"])
        for e in eu:
            if (
                abs(num(e["period"]) / per - 1) < PERIOD_MATCH
                and separation_arcsec(ra, dec, num(e["ra"]), num(e["dec"])) < EU_MATCH_ARCSEC
            ):
                m = num(e["mass"])
                a_exp = orbit.star_orbit_mas(
                    per, num(r["mstar"]), m * orbit.MSUN_PER_MJUP, num(r["parallax"])
                )
                out.append((r, str(e["target_name"]), m, num(e["mass_error_max"]), a_exp))
                break
    print(f"survey objects with a published mass: {len(out)}")
    strong = [o for o in out if o[4] >= MIN_SNR * num(o[0]["a0_err"])]
    print(f"of which expected motion ≥ {MIN_SNR} × error: {len(strong)}\n")
    print(
        "| object | status | P (d) | published e | shape used | published M | expected a₀ / error | "
        "circ. M | M (68 %) | circ. 95 % bound | 95 % bound | safe bound |"
    )
    print("|---|---|---|---|---|---|---|---|---|---|---|---|")
    tally = {"circ": 0, "mix": 0, "safe": 0, "in68": 0}
    for r, name, m, _merr, a_exp in sorted(strong, key=lambda o: -o[4] / num(o[0]["a0_err"])):
        circ95 = (
            orbit.companion_mass(
                num(r["a0_95"]), num(r["period"]), num(r["mstar"]), num(r["parallax"])
            )
            / orbit.MSUN_PER_MJUP
        )
        lo, hi = num(r["mass_lo_mj"]), num(r["mass_hi_mj"])
        tally["circ"] += m <= circ95
        tally["mix"] += m <= num(r["mass95_mj"])
        tally["safe"] += m <= num(r["mass95_safe_mj"])
        tally["in68"] += lo <= m <= hi
        ecc = next((num(e["eccentricity"]) for e in eu if str(e["target_name"]) == name), np.nan)
        print(
            f"| {name} | {r['disposition']} | {num(r['period']):.1f} | {ecc:.2f} | {r['orbit_source'].split(' ')[0]} | "
            f"{m:.1f} | {a_exp / num(r['a0_err']):.1f} | {num(r['mass_circ_mj']):.1f} | "
            f"{num(r['mass_mj']):.1f} ({lo:.1f}–{hi:.1f}) | {circ95:.1f} | {num(r['mass95_mj']):.1f} | "
            f"{num(r['mass95_safe_mj']):.1f} |"
        )
    n = len(strong)
    print(
        f"\npublished mass ≤ 95 % bound: circular {tally['circ']}/{n}, mixture {tally['mix']}/{n}, "
        f"safe {tally['safe']}/{n}; inside the 68 % interval: {tally['in68']}/{n}"
    )
    allv = [m <= num(r["mass95_mj"]) for r, _, m, _, _ in out]
    print(
        f"all objects ({len(out)}): published mass ≤ 95 % bound (mixture): {sum(allv)}/{len(out)}"
    )


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "toi_astrometry_survey_partial.csv")
