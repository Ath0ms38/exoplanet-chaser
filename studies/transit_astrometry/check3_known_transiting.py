"""Contrôle 3 : astrométrie Gaia DR4 guidée par le transit, sur des planètes et naines brunes
en transit dont la masse est mesurée (paramètres lus dans exoplanet.eu, jamais saisis à la main).

Pour chaque objet : signal attendu (demi-grand axe de l'orbite de l'étoile, en mas) à partir de
la masse publiée, puis ajustement du modèle « orbite vue par la tranche » (période et instant
de transit fixés) sur les mesures par époque, et comparaison masse Gaia / masse publiée.
"""

from __future__ import annotations

import hashlib
import io
import math
from concurrent.futures import ThreadPoolExecutor

import httpx
import numpy as np
from astropy.table import Table
from check1_single_stars import astrometry
from common import CTX, adql

from exohunter.ingest.tap import USER_AGENT
from exohunter.vet_gaia import orbit

EU_URL = "http://voparis-tap-planeto.obspm.fr/tap/sync"
EU_QUERY = (
    "SELECT target_name, star_name, ra, dec, period, tzero_tr, eccentricity, mass, "
    "mass_error_min, mass_error_max, star_mass, star_distance, mass_detection_type, detection_type "
    "FROM exoplanet.epn_core WHERE detection_type LIKE '%Primary Transit%' AND mass IS NOT NULL "
    "AND star_mass IS NOT NULL AND star_distance IS NOT NULL AND period IS NOT NULL "
    "AND tzero_tr IS NOT NULL AND period > 5"
)
MIN_EXPECTED_MAS = 0.010
OMEGA_GRID = np.arange(0.0, 360.0, 2.0)


def exoplanet_eu() -> Table:
    key = hashlib.sha256(EU_QUERY.encode()).hexdigest()[:16]

    def fetch() -> bytes:
        r = httpx.get(
            EU_URL,
            params={"REQUEST": "doQuery", "LANG": "ADQL", "QUERY": EU_QUERY, "FORMAT": "votable"},
            headers={"User-Agent": USER_AGENT},
            timeout=180,
        )
        r.raise_for_status()
        return r.content

    cached = CTX.cache.get_or_fetch(
        "exoplanet_eu", "study_check3", key, "vot", fetch, {"adql": EU_QUERY}
    )
    return Table.read(io.BytesIO(cached.read_bytes()), format="votable")


def num(x: object) -> float:
    """Valeur numérique, NaN si absente (valeur masquée du VOTable)."""
    if x is None or x is np.ma.masked:
        return math.nan
    try:
        return float(x)  # type: ignore[arg-type]
    except (TypeError, ValueError):
        return math.nan


def gaia_match(ra: float, dec: float, parallax_expected: float) -> dict[str, float] | str:
    """Source DR4 de l'hôte : dans un rayon de 30″ (mouvement propre depuis J2000), celle dont la
    parallaxe s'accorde à 20 % près avec la distance publiée. Sinon, la raison du rejet."""
    t = adql(
        "SELECT source_id, ra, dec, phot_g_mean_mag, parallax, parallax_error, ref_epoch, ruwe "
        "FROM gaiadr4.gaia_source WHERE 1 = CONTAINS(POINT('ICRS', ra, dec), "
        f"CIRCLE('ICRS', {ra:.6f}, {dec:.6f}, {30 / 3600:.6f}))",
        "study_check3_cone30",
    )
    plx = np.array([num(x) for x in t["parallax"]])
    if len(t) == 0:
        return "aucune source DR4 à moins de 30″"
    rel = np.abs(plx - parallax_expected) / parallax_expected
    ok = np.isfinite(rel) & (rel < 0.2)
    if not ok.any():
        g = np.array([num(x) for x in t["phot_g_mean_mag"]])
        i = int(np.nanargmin(g))
        why = "sans parallaxe DR4" if not np.isfinite(plx[i]) else f"ϖ = {plx[i]:.2f} mas"
        return f"hôte non identifié (source la plus brillante G = {g[i]:.1f}, {why})"
    i = int(np.flatnonzero(ok)[np.argmin(rel[ok])])
    r = t[i]
    out = {k: num(r[k]) for k in t.colnames if k != "source_id"}
    out["source_id"] = int(r["source_id"])  # entier : 19 chiffres, un flottant les arrondirait
    return out


def fit(
    ep: orbit.AstroEpochs, ref: float, per: float, tc: float, e: float
) -> tuple[orbit.OrbitResult, float]:
    """Orbite vue par la tranche ; ω balayé si l'orbite est excentrique (un paramètre de plus)."""
    omegas = [90.0] if e < 0.05 else OMEGA_GRID
    best: tuple[orbit.OrbitResult, float] | None = None
    for om in omegas:
        ee = 0.0 if e < 0.05 else e
        tp = orbit.t_peri_from_transit(tc, per, ee, om)
        res = orbit.fit_orbit(
            ep, ref, orbit.edge_on_columns(ep, orbit.edge_on_shape(ep.t_bjd, per, ee, tp, om))
        )
        if best is None or res.delta_chi2 > best[0].delta_chi2:
            best = (res, om)
    assert best is not None
    return best


def maybe_astrometry(sid: int) -> orbit.AstroEpochs | None:
    try:
        return astrometry(sid)
    except (ValueError, httpx.HTTPError) as exc:
        print(f"  {sid} : pas de mesures par époque ({type(exc).__name__}: {exc})"[:200])
        return None


def main() -> None:
    eu = exoplanet_eu()
    rows = []
    for r in eu:
        m_star, dist = num(r["star_mass"]), num(r["star_distance"])
        mp = num(r["mass"]) * orbit.MSUN_PER_MJUP
        if not (m_star > 0 and dist > 0 and mp > 0):
            continue
        expected = orbit.star_orbit_mas(float(r["period"]), m_star, mp, 1000.0 / dist)
        if expected >= MIN_EXPECTED_MAS:
            rows.append((expected, r))
    rows.sort(key=lambda x: -x[0])
    print(
        f"exoplanet.eu : {len(eu)} objets en transit avec masse ; {len(rows)} avec signal attendu ≥ {MIN_EXPECTED_MAS} mas"
    )
    matches = []
    for exp, r in rows:
        g = gaia_match(float(r["ra"]), float(r["dec"]), 1000.0 / num(r["star_distance"]))
        if isinstance(g, str):
            print(f"  {r['target_name']} : exclu, {g}")
        else:
            matches.append((exp, r, g))
    ids = sorted({int(g["source_id"]) for _, _, g in matches})
    with ThreadPoolExecutor(3) as ex:
        eps = dict(zip(ids, ex.map(maybe_astrometry, ids), strict=True))
    nss = adql(
        "SELECT source_id, solution_type, period FROM gaiadr4.nss_two_body_orbit WHERE source_id IN ("
        + ", ".join(map(str, ids))
        + ")",
        "study_check3_nss",
    )
    in_nss = {int(r["source_id"]): f"{r['solution_type']} P={float(r['period']):.1f}" for r in nss}
    print(
        "| objet | G | P (j) | e | M publiée (MJ) | a₀ attendu (mas) | a₀ Gaia (mas) | σ(a₀) | a₀ 95 % | Δχ² | M Gaia (MJ) | M 95 % (MJ) | NSS DR4 |"
    )
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for exp, r, g in matches:
        sid = int(g["source_id"])
        ep = eps[sid]
        if ep is None:
            print(
                f"| {r['target_name']} | {g['phot_g_mean_mag']:.1f} | — mesures par époque absentes |||||||||||"
            )
            continue
        per, tc = float(r["period"]), float(r["tzero_tr"])
        if tc < 2400000:
            tc += 2400000.0
        e = num(r["eccentricity"])
        e = e if math.isfinite(e) else 0.0
        res, _ = fit(ep, orbit.year_to_jd(g["ref_epoch"]), per, tc, e)
        amp, up95, _ = orbit.edge_on_amplitude(res)
        sig = math.sqrt(max(np.trace(res.orbit_cov) / 2, 0.0))
        plx, m_star = g["parallax"], float(r["star_mass"])
        m_fit = orbit.companion_mass(amp, per, m_star, plx) / orbit.MSUN_PER_MJUP
        m_95 = orbit.companion_mass(up95, per, m_star, plx) / orbit.MSUN_PER_MJUP
        print(
            f"| {r['target_name']} | {g['phot_g_mean_mag']:.1f} | {per:.2f} | {e:.2f} | {float(r['mass']):.2f} | "
            f"{exp:.3f} | {amp:.3f} | {sig:.3f} | {up95:.3f} | {res.delta_chi2:.1f} | {m_fit:.1f} | {m_95:.1f} | "
            f"{in_nss.get(sid, '—')} |"
        )


if __name__ == "__main__":
    main()
