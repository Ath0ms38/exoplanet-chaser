"""Check "scatter of Gaia DR4 radial velocities" (idea taken from shikharsehgal1, checks/gaia_rv.py).

A stellar companion on an orbit of a few days gives a semi-amplitude K of tens of km/s; Gaia's
per-epoch velocities, drawn at nearly random phases, then have a scatter of about K/√2. This check
uses only the series summaries (TAP service, which works when the per-epoch data server is down):
gaiadr4.all_source_rvs (robust standard deviation, mean error, number of epochs, constancy
p-value, double-line fraction) and the SB1 orbit if there is one.

For each star: intrinsic scatter (beyond the errors), 95 % upper bound (χ² law), then the maximum
companion mass at the TESS period (exact mass function, i = 90°) and the mass of a companion
compatible with the measured excess.

Positive control: the 7 candidates kept by shikharsehgal1 (their result: 6 "exclude
> ~0.1 M☉", 1 "not constraining"). Output: reports/gaia362_gaia_rv_scatter.csv.
"""

from __future__ import annotations

import csv
import math
import sys
from pathlib import Path

from scipy.optimize import brentq
from scipy.stats import chi2

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "transit_astrometry"))
from common import CTX, adql

from exohunter.vet_gaia import orbit

OURS = CTX.root / "reports/gaia362_quick_tess_check.csv"
OUT = CTX.root / "reports/gaia362_gaia_rv_scatter.csv"
BORDERLINE = [48068132, 381019928, 466131082, 78685651, 287941186, 388560514, 379582440]
THEIR_KEPT = [106734003, 67326516, 343804430, 210523180, 339045240, 445282089, 462737661]
G_SI, MSUN, DAY = 6.674e-11, 1.989e30, 86400.0
MJ_PER_MSUN = 1.0 / orbit.MSUN_PER_MJUP


def f(x: object) -> float:
    try:
        v = float(x)  # type: ignore[arg-type]
    except (TypeError, ValueError):
        return math.nan
    return v if math.isfinite(v) else math.nan


def k_of(m2_msun: float, m1: float, per_d: float) -> float:
    """Star's semi-amplitude (km/s), circular orbit seen edge-on."""
    p = per_d * DAY
    m2, mt = m2_msun * MSUN, (m1 + m2_msun) * MSUN
    return (2 * math.pi * G_SI / p) ** (1 / 3) * m2 / mt ** (2 / 3) / 1e3


def m2_of(k_kms: float, m1: float, per_d: float) -> float:
    """Companion mass (M☉) giving semi-amplitude k, or inf above 3 M☉."""
    if k_kms <= 0:
        return 0.0
    if k_of(3.0, m1, per_d) < k_kms:
        return math.inf
    return float(brentq(lambda m: k_of(m, m1, per_d) - k_kms, 1e-6, 3.0))


def main() -> None:
    ours = {int(float(r["tic"])): r for r in csv.DictReader(OURS.open()) if r.get("tic")}
    tics = BORDERLINE + THEIR_KEPT
    sid = {t: int(ours[t]["source_id"]) for t in tics}
    ids = ", ".join(str(s) for s in sid.values())
    rv = adql(
        "SELECT source_id, rv_std_dev_robust, rv_mean_of_errors_robust, rv_nb_stat_transits_robust, "
        "rv_std_dev, rv_mean_of_errors, rv_nb_stat_transits, rv_chisq_pvalue, rv_uwe, "
        "fraction_double_lined, rv_assumed_sb2, rv_amplitude_robust, rv_template_teff, rv_template_vsini, "
        "grvs_mag "
        f"FROM gaiadr4.all_source_rvs WHERE source_id IN ({ids})",
        "study_gaia362_rv_stats",
    )
    rvd = {int(r["source_id"]): r for r in rv}
    ap = adql(
        f"SELECT source_id, mass_flame, radius_flame FROM gaiadr4.ap_xp WHERE source_id IN ({ids})",
        "study_gaia362_flame",
    )
    apd = {int(r["source_id"]): r for r in ap}
    nss = adql(
        "SELECT source_id, solution_type, period, semi_amplitude_primary, significance "
        f"FROM gaiadr4.nss_two_body_orbit WHERE source_id IN ({ids})",
        "study_gaia362_nss",
    )
    nssd: dict[int, list[str]] = {}
    for r in nss:
        nssd.setdefault(int(r["source_id"]), []).append(
            f"{r['solution_type']} P={f(r['period']):.3f} K={f(r['semi_amplitude_primary']):.1f}"
        )
    rows = []
    for t in tics:
        s = sid[t]
        per = f(ours[t]["tess_period"]) or f(ours[t]["gaia_period"])
        m1 = f(apd[s]["mass_flame"]) if s in apd else math.nan
        m1_src = "FLAME"
        if not m1 > 0:
            m1, m1_src = 1.0, "assumed 1 M☉"
        o: dict[str, object] = {
            "group": "borderline" if t in BORDERLINE else "their 7",
            "tic": t,
            "source_id": s,
            "period": per,
            "m1": m1,
            "m1_source": m1_src,
            "nss": " | ".join(nssd.get(s, [])),
        }
        r = rvd.get(s)
        n = (
            int(f(r["rv_nb_stat_transits_robust"]))
            if r is not None and f(r["rv_nb_stat_transits_robust"]) > 0
            else 0
        )
        if r is None or n < 3:
            o["verdict"] = "no usable Gaia velocities"
            o["n_epochs"] = n
            rows.append(o)
            continue
        sd, err = f(r["rv_std_dev_robust"]), f(r["rv_mean_of_errors_robust"])
        s_ex = math.sqrt(max(sd**2 - err**2, 0.0))
        s95 = math.sqrt(max(sd**2 * (n - 1) / chi2.ppf(0.05, n - 1) - err**2, 0.0))
        k95 = math.sqrt(2) * s95
        m95 = m2_of(k95, m1, per)
        k_star = k_of(0.1, m1, per)
        o |= {
            "n_epochs": n,
            "rv_std_robust": sd,
            "rv_err_mean": err,
            "rv_chisq_pvalue": f(r["rv_chisq_pvalue"]),
            "fraction_double_lined": f(r["fraction_double_lined"]),
            "excess_rms": s_ex,
            "k_95": k95,
            "m2_95_mj": m95 * MJ_PER_MSUN,
            "k_for_0.1msun": k_star,
        }
        if m95 < 0.08:
            o["verdict"] = f"excludes a companion > {m95 * MJ_PER_MSUN:.0f} MJ"
        elif s_ex > 0 and f(r["rv_chisq_pvalue"]) < 1e-3:
            o["verdict"] = (
                f"excess scatter: companion ~{m2_of(math.sqrt(2) * s_ex, m1, per) * MJ_PER_MSUN:.0f} MJ ?"
            )
        else:
            o["verdict"] = f"not constraining (bound {m95 * MJ_PER_MSUN:.0f} MJ)"
        rows.append(o)
    keys: list[str] = []
    for o in rows:
        keys += [k for k in o if k not in keys]
    with OUT.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        w.writerows(rows)
    print(f"written: {OUT.relative_to(CTX.root)}")
    for o in rows:
        extra = (
            f"N={o['n_epochs']} σ={f(o.get('rv_std_robust')):.2f} err={f(o.get('rv_err_mean')):.2f} km/s "
            f"p={f(o.get('rv_chisq_pvalue')):.2g} K95={f(o.get('k_95')):.1f} (0.1 M☉ → K={f(o.get('k_for_0.1msun')):.1f})"
            if "k_95" in o
            else f"N={o.get('n_epochs')}"
        )
        print(
            f"  [{o['group']:10s}] TIC {o['tic']:>10} P={f(o['period']):6.3f} M*={f(o['m1']):.2f} | {extra} → {o['verdict']}"
            + (f" | NSS: {o['nss']}" if o["nss"] else "")
        )


if __name__ == "__main__":
    main()
