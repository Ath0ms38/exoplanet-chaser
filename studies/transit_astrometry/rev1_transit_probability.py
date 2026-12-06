"""Étude « inverse » 1 : parmi les candidats astrométriques de Gaia DR4 (Gaia-ASOI), lesquels
pourraient transiter, et TESS pourrait-il voir le transit ?

Pour chaque orbite publiée (nss_two_body_orbit) :
- probabilité de transit : inclinaison Gaia i ± σ_i (loi normale) dans la fenêtre
  |cos i| < (R* + R_c)/a × (1 + e sin ω)/(1 − e²) ; ω des orbites astrométriques connu à 180° près :
  moyenne des deux orientations ;
- profondeur (R_c/R*)², durée, instant de conjonction prédit et son incertitude en 2021,5
  (milieu des données TESS), propagée depuis t_periastron, la période et ω ;
- masses : nss_masses (m1, m2) ; rayon de l'étoile : ap_xp (FLAME, sinon GSP-Phot).
Contrôle positif : candidats déjà connus pour transiter (TOI d'ExoFOP, même période).
Sorties : reports/inverse_probabilites_transit.csv et un résumé à l'écran.
"""

from __future__ import annotations

import csv
import math

import numpy as np
from astropy.table import Table
from common import CTX, adql
from scipy.stats import norm

from exohunter.registry.crossmatch import separation_arcsec
from exohunter.vet_gaia import orbit

OUT = CTX.root / "reports/inverse_probabilites_transit.csv"
TOI_CSV = CTX.root / "data/raw/exofop/toi/2026-12-06.csv"
RSUN_AU = 0.00465047
TESS_MID_JD = orbit.year_to_jd(2021.5)
J2017_5 = orbit.year_to_jd(2017.5)
QUERY = (
    "SELECT c.source_id, c.gaia_candidate_id, c.known_system, c.comments, n.solution_type, "
    "n.period, n.period_error, n.eccentricity, n.eccentricity_error, n.arg_periastron, "
    "n.arg_periastron_error, n.t_periastron, n.t_periastron_error, n.inclination, "
    "n.inclination_error, n.semi_major_axis, n.significance, m.m1, m.m2, m.m2_lower, "
    "m.m2_upper, m.fluxratio, x.radius_flame, x.radius_gspphot, x.mass_flame, g.ra, g.dec, g.parallax, "
    "g.phot_g_mean_mag, g.ecl_lat "
    "FROM gaiadr4.gaia_exoplanet_candidates AS c "
    "JOIN gaiadr4.nss_two_body_orbit AS n ON c.source_id = n.source_id "
    "JOIN gaiadr4.gaia_source AS g ON c.source_id = g.source_id "
    "LEFT JOIN gaiadr4.nss_masses AS m ON c.source_id = m.source_id "
    "LEFT JOIN gaiadr4.ap_xp AS x ON c.source_id = x.source_id "
    "WHERE c.gaia_candidate_id LIKE 'Gaia-ASOI%' AND n.inclination IS NOT NULL"
)


def f(x: object) -> float:
    if x is None or x is np.ma.masked:
        return math.nan
    try:
        v = float(x)  # type: ignore[arg-type]
    except (TypeError, ValueError):
        return math.nan
    return v


def conj_time(tp: float, per: float, e: float, w_deg: float) -> float:
    """Instant de conjonction (transit) après le périastre, ν = 90° − ω."""
    nu = math.pi / 2 - math.radians(w_deg)
    ea = 2 * math.atan2(math.sqrt(1 - e) * math.sin(nu / 2), math.sqrt(1 + e) * math.cos(nu / 2))
    return tp + per * ((ea - e * math.sin(ea)) / (2 * math.pi) % 1.0)


def analyse(r: Table.Row) -> dict[str, object] | None:
    per, e, w = f(r["period"]), f(r["eccentricity"]), f(r["arg_periastron"])
    inc, s_inc = f(r["inclination"]), f(r["inclination_error"])
    # masses : nss_masses ; sinon FLAME pour l'étoile et a₀ (compagnon sombre) pour le compagnon
    m1, m2 = f(r["m1"]), f(r["m2"])
    mass_src = "nss_masses"
    if not m1 > 0:
        m1, mass_src = f(r["mass_flame"]), "FLAME + a₀"
    plx, a0 = f(r["parallax"]), f(r["semi_major_axis"])
    if not m2 > 0 and m1 > 0 and plx > 0 and a0 > 0 and per > 0:
        m2, mass_src = (
            orbit.companion_mass(a0, per, m1, plx),
            "FLAME + a₀" if mass_src != "nss_masses" else "nss m1 + a₀",
        )
    rstar = f(r["radius_flame"])
    rstar = rstar if rstar > 0 else f(r["radius_gspphot"])
    r_src = "Gaia"
    if not rstar > 0 and m1 > 0:
        rstar, r_src = m1**0.8, "R ≈ M^0,8"
    if not (
        per > 0 and math.isfinite(inc) and s_inc > 0 and m1 > 0 and 0 < m2 < math.inf and rstar > 0
    ):
        return None
    e = e if math.isfinite(e) else 0.0
    w = w if math.isfinite(w) else 90.0
    a_au = ((m1 + m2) * (per / 365.25) ** 2) ** (1 / 3)
    rc = max(0.1, m2) if m2 < 1.0 else m2**0.8  # R☉ : ~1 RJ jusqu'à 0,1 M☉, puis R ≈ M
    p_tr, durs = [], []
    for ww in (w, w + 180.0):
        boost = (1 + e * math.sin(math.radians(ww))) / (1 - e * e)
        k = min((rstar + rc) * RSUN_AU / a_au * boost, 1.0)
        lo = math.degrees(math.acos(k))
        p_tr.append(float(norm.cdf(180 - lo, inc, s_inc) - norm.cdf(lo, inc, s_inc)))
        durs.append(per / math.pi * rstar * RSUN_AU / a_au * math.sqrt(1 - e * e) / boost)
    tp = J2017_5 + f(r["t_periastron"])
    n_cyc = (TESS_MID_JD - tp) / per
    s_tp, s_p, s_w = f(r["t_periastron_error"]), f(r["period_error"]), f(r["arg_periastron_error"])
    s_tc = math.sqrt(
        (s_tp if math.isfinite(s_tp) else 0.0) ** 2
        + (n_cyc * (s_p if math.isfinite(s_p) else 0.0)) ** 2
        + (per / (2 * math.pi) * math.radians(s_w if math.isfinite(s_w) else 0.0)) ** 2
    )
    return {
        "source_id": int(r["source_id"]),
        "candidate": str(r["gaia_candidate_id"]),
        "known_system": str(r["known_system"] or ""),
        "solution_type": str(r["solution_type"]),
        "significance": f(r["significance"]),
        "ra": f(r["ra"]),
        "dec": f(r["dec"]),
        "g_mag": f(r["phot_g_mean_mag"]),
        "ecl_lat": f(r["ecl_lat"]),
        "period": per,
        "e": e,
        "inclination": inc,
        "inclination_error": s_inc,
        "m1": m1,
        "m2_mj": m2 / orbit.MSUN_PER_MJUP,
        "rstar": rstar,
        "mass_source": mass_src,
        "radius_source": r_src,
        "a_au": a_au,
        "p_transit": float(np.mean(p_tr)),
        "p_transit_geom": float(np.mean([min((rstar + rc) * RSUN_AU / a_au, 1.0)])),
        "depth": (rc / rstar) ** 2,
        "duration_h": float(np.mean(durs)) * 24,
        "t_conj_bjd": conj_time(tp, per, e, w),
        "t_conj_alt_bjd": conj_time(tp, per, e, w + 180.0),
        "sigma_tc_2021_d": s_tc,
        "sigma_tp_d": s_tp if math.isfinite(s_tp) else 0.0,
        "sigma_p_d": s_p if math.isfinite(s_p) else 0.0,
        "sigma_w_d": per / (2 * math.pi) * math.radians(s_w if math.isfinite(s_w) else 0.0),
        "t_peri_bjd": tp,
    }


def main() -> None:
    t = adql(QUERY, "study_rev_orbits")
    print(
        f"orbites (candidats ASOI avec inclinaison) : {len(t)} ; étoiles : {len(set(t['source_id']))}"
    )
    best: dict[int, dict[str, object]] = {}
    for r in t:
        a = analyse(r)
        if a is None:
            continue
        sid = int(a["source_id"])  # type: ignore[call-overload]
        if sid not in best or float(a["significance"]) > float(best[sid]["significance"]):  # type: ignore[arg-type]
            best[sid] = a
    rows = list(best.values())
    print(f"étoiles analysables (masses, rayon, inclinaison) : {len(rows)}")

    # contrôle positif : TOI déjà connus à la même période
    tois = Table.read(TOI_CSV, format="csv")
    from exohunter.pipeline import parse_coord

    toi_pos = []
    for x in tois:
        try:
            ra, dec = parse_coord(x["RA"], x["Dec"])
        except Exception:
            continue
        toi_pos.append(
            (ra, dec, f(x["Period (days)"]), str(x["TOI"]), str(x["TFOPWG Disposition"]))
        )
    toi_ra = np.array([p[0] for p in toi_pos])
    toi_dec = np.array([p[1] for p in toi_pos])
    for a in rows:
        a["toi"] = ""
        near = np.nonzero(
            (np.abs(toi_dec - float(a["dec"])) < 10 / 3600)  # type: ignore[arg-type]
            & (np.abs((toi_ra - float(a["ra"]) + 180) % 360 - 180) < 0.1)  # type: ignore[arg-type]
        )[0]
        for k in near:
            ra, dec, p, name, disp = toi_pos[k]
            if separation_arcsec(float(a["ra"]), float(a["dec"]), ra, dec) < 5:  # type: ignore[arg-type]
                same = p > 0 and abs(p / float(a["period"]) - 1) < 0.02  # type: ignore[arg-type]
                a["toi"] = f"TOI-{name} {disp} P={p:.2f}" + (" (même période)" if same else "")

    with OUT.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"écrit : {OUT.relative_to(CTX.root)}\n")

    def arr(k: str) -> np.ndarray:
        return np.array([float(a[k]) for a in rows])  # type: ignore[arg-type]

    p, m2, per, stc = arr("p_transit"), arr("m2_mj"), arr("period"), arr("sigma_tc_2021_d")
    for lab, sel in (
        ("planète (< 13 MJ)", m2 < 13),
        ("naine brune (13–80 MJ)", (m2 >= 13) & (m2 < 80)),
        ("étoile (≥ 80 MJ)", m2 >= 80),
    ):
        print(
            f"{lab:24s} N = {sel.sum():5d} ; transits attendus (Σ probabilités) : {p[sel].sum():6.1f} ; "
            f"P > 10 % : {np.sum(p[sel] > 0.1):4d} ; P > 50 % : {np.sum(p[sel] > 0.5):4d}"
        )
    print(
        f"\npériodes : médiane {np.median(per):.0f} j ; quantiles 10/90 % {np.percentile(per, 10):.0f}/{np.percentile(per, 90):.0f} j"
    )
    good = p > 0.1
    print(
        f"incertitude sur l'instant du transit en 2021,5 (P > 10 %) : médiane {np.median(stc[good]):.1f} j ; "
        f"< 5 j : {np.sum(stc[good] < 5)} ; < 1 j : {np.sum(stc[good] < 1)}"
    )
    known = [a for a in rows if a["toi"]]
    print(
        f"\ncontrôle positif : {len(known)} candidats ASOI à moins de 5″ d'un TOI ; même période : "
        f"{sum('même période' in str(a['toi']) for a in known)}"
    )
    for a in sorted(known, key=lambda a: -float(a["p_transit"]))[:15]:  # type: ignore[arg-type]
        print(
            f"  {a['candidate']} {a['toi']} | Gaia P={float(a['period']):.2f} j i={float(a['inclination']):.1f}±"
            f"{float(a['inclination_error']):.1f}° m2={float(a['m2_mj']):.0f} MJ P_tr={float(a['p_transit']):.2f}"
        )


if __name__ == "__main__":
    main()
