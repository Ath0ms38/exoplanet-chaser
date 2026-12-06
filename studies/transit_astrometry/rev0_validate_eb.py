"""Étude « inverse » 0 : les inclinaisons et les instants de conjonction des orbites astrométriques
Gaia DR4 sont-ils fiables ? Test sur les binaires à éclipses TESS (Prša et al. 2022), vues par la
tranche par construction et dont l'instant d'éclipse est mesuré.

- inclinaison : écart à 90° (ou à 90° modulo le sens de parcours) en unités de σ_i ;
- instant : conjonction prédite par Gaia (t_periastron, P, e, ω ; deux orientations) comparée à
  l'éclipse primaire TESS, ramenée au cycle le plus proche, en unités de σ propagé.
"""

from __future__ import annotations

import math

import numpy as np
from astropy.table import vstack
from check6_eclipsing_sb1 import BTJD_OFFSET, tess_ebs
from common import adql
from rev1_transit_probability import J2017_5, conj_time

from exohunter.registry.crossmatch import separation_arcsec

QUERY = (
    "SELECT n.source_id, n.solution_type, n.period, n.period_error, n.eccentricity, "
    "n.arg_periastron, n.arg_periastron_error, n.t_periastron, n.t_periastron_error, "
    "n.inclination, n.inclination_error, n.semi_major_axis, n.significance, g.ra, g.dec "
    "FROM gaiadr4.nss_two_body_orbit AS n JOIN gaiadr4.gaia_source AS g "
    "ON n.source_id = g.source_id WHERE n.inclination IS NOT NULL AND n.period > 3 "
    "AND (n.solution_type LIKE 'Orbital%' OR n.solution_type LIKE 'AstroSpectro%')"
)
BATCH = 150  # cercles de 5″ par requête


def f(x: object) -> float:
    try:
        v = float(x)  # type: ignore[arg-type]
    except (TypeError, ValueError):
        return math.nan
    return v if math.isfinite(v) else math.nan


def main() -> None:
    ebs = tess_ebs()
    pos = []
    for e in ebs:
        ra, dec = f(e["RAJ2000"]), f(e["DEJ2000"])
        pmra, pmde = f(e["pmRA"]), f(e["pmDE"])
        if math.isfinite(pmra) and math.isfinite(pmde):
            dec += pmde * 17.5 / 3.6e6
            ra += pmra * 17.5 / 3.6e6 / math.cos(math.radians(dec))
        if math.isfinite(ra) and math.isfinite(dec):
            pos.append((ra, dec))
    parts = []
    for k in range(0, len(pos), BATCH):
        circles = " OR ".join(
            f"1 = CONTAINS(POINT('ICRS', g.ra, g.dec), CIRCLE('ICRS', {ra:.6f}, {dec:.6f}, {5 / 3600:.6f}))"
            for ra, dec in pos[k : k + BATCH]
        )
        parts.append(adql(QUERY + f" AND ({circles})", "study_rev0_orbits_eb"))
    orb = vstack([t for t in parts if len(t)])
    print(f"orbites astrométriques DR4 (P > 3 j) près des binaires à éclipses TESS : {len(orb)}")
    o_ra, o_dec = np.asarray(orb["ra"], float), np.asarray(orb["dec"], float)
    res = []
    for e in ebs:
        ra, dec = f(e["RAJ2000"]), f(e["DEJ2000"])
        pmra, pmde = f(e["pmRA"]), f(e["pmDE"])
        if math.isfinite(pmra) and math.isfinite(pmde):
            dec += pmde * 17.5 / 3.6e6
            ra += pmra * 17.5 / 3.6e6 / math.cos(math.radians(dec))
        near = np.nonzero(
            (np.abs(o_dec - dec) < 5 / 3600)
            & (np.abs((o_ra - ra + 180) % 360 - 180) * math.cos(math.radians(dec)) < 5 / 3600)
        )[0]
        per_eb, t_eb = f(e["Per"]), f(e["BJD0"]) + BTJD_OFFSET
        for k in near:
            o = orb[k]
            per = f(o["period"])
            if (
                separation_arcsec(ra, dec, f(o["ra"]), f(o["dec"])) > 3
                or not abs(per / per_eb - 1) < 0.01
            ):
                continue
            inc, s_inc = f(o["inclination"]), f(o["inclination_error"])
            ecc = f(o["eccentricity"]) if math.isfinite(f(o["eccentricity"])) else 0.0
            w = f(o["arg_periastron"]) if math.isfinite(f(o["arg_periastron"])) else 90.0
            tp = J2017_5 + f(o["t_periastron"])
            best = None
            for ww in (w, w + 180.0):
                tc = conj_time(tp, per, ecc, ww)
                n = round((t_eb - tc) / per)
                d = t_eb - (tc + n * per)
                s_tp = f(o["t_periastron_error"]) or 0.0
                s_p = f(o["period_error"]) or 0.0
                s_w = per / (2 * math.pi) * math.radians(f(o["arg_periastron_error"]) or 0.0)
                sig = math.sqrt(s_tp**2 + (n * s_p) ** 2 + s_w**2)
                if best is None or abs(d) < abs(best[0]):
                    best = (d, sig)
            assert best is not None
            res.append(
                {
                    "type": str(o["solution_type"]),
                    "z_inc": (inc - 90.0) / s_inc,
                    "inc": inc,
                    "s_inc": s_inc,
                    "dt": best[0],
                    "z_t": best[0] / best[1] if best[1] > 0 else math.nan,
                    "dphase": best[0] / per,
                    "sig_t": best[1],
                    "per": per,
                }
            )
    print(f"binaires à éclipses TESS avec orbite astrométrique DR4 (même période) : {len(res)}")
    if not res:
        return
    z_inc = np.array([r["z_inc"] for r in res])
    z_t = np.array([r["z_t"] for r in res])
    dph = np.array([abs(r["dphase"]) for r in res])
    rstd = lambda x: 1.4826 * float(np.median(np.abs(x - np.median(x))))  # noqa: E731
    print(
        f"inclinaison : médiane {np.median([r['inc'] for r in res]):.1f}°, (i − 90)/σ : médiane "
        f"{np.median(z_inc):+.2f}, dispersion robuste {rstd(z_inc):.2f} (1 si les erreurs sont justes) ; "
        f"|z| < 2 : {np.mean(np.abs(z_inc) < 2):.0%}"
    )
    print(
        f"instant de conjonction : (prédit − observé)/σ : médiane {np.nanmedian(z_t):+.2f}, dispersion "
        f"robuste {rstd(z_t[np.isfinite(z_t)]):.2f} ; |z| < 2 : {np.mean(np.abs(z_t) < 2):.0%} ; "
        f"écart en phase : médiane {np.median(dph):.3f}, < 0,05 : {np.mean(dph < 0.05):.0%}"
    )
    print(
        "(une orientation sur deux est fausse pour les orbites astrométriques : la plus proche est "
        "retenue, ce qui favorise un peu l'accord ; les deux sont gardées dans le rendement)"
    )
    for r in sorted(res, key=lambda r: r["per"])[:40]:
        print(
            f"  {r['type']:22s} P={r['per']:7.1f} i={r['inc']:6.1f}±{r['s_inc']:4.1f}  Δt={r['dt']:+7.2f} j "
            f"(σ={r['sig_t']:.2f}) Δphase={r['dphase']:+.3f}"
        )


if __name__ == "__main__":
    main()
