"""Relevé : astrométrie Gaia DR4 guidée par le transit pour les TOI d'ExoFOP où une naine brune
serait détectable.

Étapes (toutes reprennent depuis le cache) :
1. sélection : période ≥ 5 j, distance connue, compagnon de 40 MJ → a₀ ≥ 0,04 mas, phase du
   transit connue à 0,05 cycle près à l'époque Gaia (erreurs de période et d'époque d'ExoFOP) ;
2. identification DR4 : position à moins de 3″ (positions ExoFOP proches de l'époque Gaia) et
   parallaxe à 25 % de la distance ExoFOP ;
3. mesures par époque (DataLink, source vérifiée dans le fichier) ;
4. forme de l'orbite (excentricité e, orientation ω), par ordre de préférence :
   A. orbite Gaia DR4 publiée (nss_two_body_orbit) à la période du transit : e de Gaia, ω et
      ω + 180° (les orbites astrométriques laissent ω indéterminé à 180° près ; les mesures
      tranchent quand le signal est fort) ;
   A′. excentricité publiée dans exoplanet.eu (avec barres d'erreur) : e fixé, ω uniforme ;
   C. inconnue : grille d'excentricités pondérée par la loi de Kipping (2013), ω uniforme ; plus
      une borne « sûre » : la pire excentricité jusqu'à E_MAX_SAFE ;
5. détection : orbite circulaire (ou formes Gaia connues), probabilité de fausse alarme
   empirique (périodes et phases tirées au hasard sur la même étoile, mêmes formes) ;
6. masse : loi a posteriori de l'amplitude, mélange des formes ; masse d'un compagnon sombre ;
   erreurs multipliées par le facteur empirique du contrôle 6 (orbit.EMPIRICAL_ERROR_SCALE) ;
7. compagnon lumineux ? (TOI avec un indice de mouvement, FAP ≤ 1 %) : recherche d'éclipse
   secondaire à toutes les phases dans les courbes TESS. Un compagnon qui brille déplace le
   photocentre moins que l'étoile : la masse « compagnon sombre » ne vaut plus (cas réel
   TOI-1635.01 : 52 MJ annoncés, éclipse secondaire de 7,7 %, c'est une étoile).

Sorties : reports/releve_toi_astrometrie.csv et un résumé à l'écran.

`--partiel` : analyse seulement les étoiles dont les mesures sont déjà en cache, pendant qu'un
autre relevé télécharge ; écrit reports/releve_toi_astrometrie_partiel.csv.
"""

from __future__ import annotations

import csv
import math
import os
import sys
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict, dataclass

import numpy as np
from astropy.table import Table
from check1_single_stars import astrometry
from common import CTX, adql, eu_query

from exohunter.pipeline import Eph, parse_coord, prepare, tess_data
from exohunter.registry.crossmatch import separation_arcsec
from exohunter.vet_gaia import orbit
from exohunter.vet_tess.photometric import secondary_scan
from exohunter.vetting import Thresholds

TOI_CSV = CTX.root / "data/raw/exofop/toi/2026-12-06.csv"
OUT = CTX.root / "reports/releve_toi_astrometrie.csv"
OUT_PARTIAL = CTX.root / "reports/releve_toi_astrometrie_partiel.csv"
GAIA_MID_JD = orbit.year_to_jd(2017.4)
MIN_A40_MAS = 0.04
MAX_PHASE_SIGMA = 0.05
N_TRIALS, N_TRIALS_MORE = 200, 2000
PERIOD_MATCH = 0.01  # orbite publiée retenue si sa période est à 1 % de celle du transit
E_MAX_SAFE = 0.5
ERR = orbit.EMPIRICAL_ERROR_SCALE
FAP_CHECK_LUMINOUS = 0.01
EU_MATCH_ARCSEC = 30.0  # positions exoplanet.eu en J2000 ; la période départage
EU_QUERY = (
    "SELECT target_name, ra, dec, period, eccentricity, eccentricity_error_min, "
    "eccentricity_error_max FROM exoplanet.epn_core WHERE eccentricity IS NOT NULL "
    "AND period IS NOT NULL AND period > 4"
)


def num(x: object) -> float:
    if x is None or x is np.ma.masked:
        return math.nan
    try:
        v = float(x)  # type: ignore[arg-type]
    except (TypeError, ValueError):
        return math.nan
    return v


@dataclass
class Row:
    toi: str
    tic: int
    disposition: str
    period: float
    t0: float
    phase_sigma: float
    dist_pc: float
    mstar: float
    mstar_assumed: bool
    ra: float
    dec: float
    dur_h: float
    depth_ppm: float
    gaia_id: int | None = None
    ref_epoch: float = math.nan
    g_mag: float = math.nan
    ruwe: float = math.nan
    parallax: float = math.nan
    n_epochs: int = 0
    noise_scale: float = math.nan
    # détection (orbite circulaire, ou formes Gaia connues)
    delta_chi2: float = math.nan
    fap_empirical: float = math.nan
    n_trials: int = 0
    # modèle circulaire seul (pour comparaison)
    a0: float = math.nan
    a0_err: float = math.nan
    a0_95: float = math.nan
    mass_circ_mj: float = math.nan
    # forme de l'orbite et masse (loi a posteriori, mélange des formes)
    orbit_source: str = ""
    e_best: float = math.nan
    a0_post: float = math.nan
    mass_mj: float = math.nan
    mass_lo_mj: float = math.nan
    mass_hi_mj: float = math.nan
    mass95_mj: float = math.nan
    mass95_safe_mj: float = math.nan
    # compagnon lumineux : éclipse secondaire dans TESS (TOI avec FAP ≤ 1 %)
    sec_sigma: float = math.nan
    sec_phase: float = math.nan
    sec_depth_ratio: float = math.nan  # profondeur secondaire / primaire
    luminous: str = ""  # oui, non, non vérifié
    nss: str = ""
    status: str = ""


@dataclass(frozen=True)
class Known:
    """Formes candidates (e, ω) connues d'avance pour une étoile."""

    source: str
    e: np.ndarray
    omega: np.ndarray
    detect: bool  # aussi utilisées pour la détection (orbites Gaia)


def select() -> list[Row]:
    rows = []
    for r in Table.read(TOI_CSV, format="csv"):
        per, dist = num(r["Period (days)"]), num(r["Stellar Distance (pc)"])
        if not (per >= 5 and dist > 0):
            continue
        m = num(r["Stellar Mass (M_Sun)"])
        assumed = not m > 0
        m = 1.0 if assumed else m
        if orbit.star_orbit_mas(per, m, 40 * orbit.MSUN_PER_MJUP, 1000 / dist) < MIN_A40_MAS:
            continue
        t0, et0, ep = num(r["Epoch (BJD)"]), num(r["Epoch (BJD) err"]), num(r["Period (days) err"])
        n_cyc = abs(GAIA_MID_JD - t0) / per
        sig = math.hypot(et0 if math.isfinite(et0) else 0.0, n_cyc * ep) / per
        if not sig < MAX_PHASE_SIGMA:
            continue
        ra, dec = parse_coord(r["RA"], r["Dec"])
        disp = str(r["TFOPWG Disposition"]).strip()
        dur_h, depth = num(r["Duration (hours)"]), num(r["Depth (ppm)"])
        rows.append(
            Row(
                str(r["TOI"]),
                int(r["TIC ID"]),
                disp,
                per,
                t0,
                sig,
                dist,
                m,
                assumed,
                ra,
                dec,
                dur_h,
                depth,
            )
        )
    return rows


def identify(row: Row) -> None:
    ra, dec = row.ra, row.dec
    t = adql(
        "SELECT source_id, ra, dec, pmra, pmdec, ref_epoch, phot_g_mean_mag, parallax, ruwe "
        "FROM gaiadr4.gaia_source WHERE 1 = CONTAINS(POINT('ICRS', ra, dec), "
        f"CIRCLE('ICRS', {ra:.6f}, {dec:.6f}, {10 / 3600:.6f}))",
        "study_survey_cone",
    )
    best, best_sep = None, math.inf
    for g in t:
        plx = num(g["parallax"])
        if not (math.isfinite(plx) and abs(plx - 1000 / row.dist_pc) < 0.25 * 1000 / row.dist_pc):
            continue
        # Positions ExoFOP proches de l'époque Gaia (vérifié : 0,1 à 0,5″ sans propagation).
        sep = separation_arcsec(ra, dec, float(g["ra"]), float(g["dec"]))
        if sep < best_sep:
            best, best_sep = g, sep
    if best is None or best_sep > 3.0:
        row.status = "hôte DR4 non identifié"
        return
    row.gaia_id = int(best["source_id"])
    row.g_mag, row.ruwe, row.parallax = (
        num(best["phot_g_mean_mag"]),
        num(best["ruwe"]),
        num(best["parallax"]),
    )
    row.ref_epoch = num(best["ref_epoch"])


# ------------------------------------------------------------------ forme de l'orbite


def nss_solutions(ids: list[int]) -> dict[int, list[dict[str, float | str]]]:
    out: dict[int, list[dict[str, float | str]]] = {}
    for i in range(0, len(ids), 400):
        chunk = ids[i : i + 400]
        for r in adql(
            "SELECT source_id, solution_type, period, eccentricity, arg_periastron "
            "FROM gaiadr4.nss_two_body_orbit WHERE source_id IN ("
            + ", ".join(map(str, chunk))
            + ")",
            "study_survey_nss_shape",
        ):
            out.setdefault(int(r["source_id"]), []).append(
                {
                    "type": str(r["solution_type"]),
                    "period": num(r["period"]),
                    "e": num(r["eccentricity"]),
                    "omega": num(r["arg_periastron"]),
                }
            )
    return out


def known_from_nss(sols: list[dict[str, float | str]], period: float) -> Known | None:
    es, ws, types = [], [], []
    for s in sols:
        p, e, w = float(s["period"]), float(s["e"]), float(s["omega"])
        if not (abs(p / period - 1) < PERIOD_MATCH and math.isfinite(e) and math.isfinite(w)):
            continue
        es += [e, e]
        ws += [w, w + 180.0]
        types.append(str(s["type"]))
    if not es:
        return None
    return Known(f"Gaia DR4 {'+'.join(sorted(set(types)))}", np.array(es), np.array(ws), True)


def eu_eccentricities() -> Table:
    return eu_query(EU_QUERY, "study_survey_ecc")


def known_from_eu(eu: Table, row: Row) -> Known | None:
    best = None
    for r in eu:
        p, e, emax = num(r["period"]), num(r["eccentricity"]), num(r["eccentricity_error_max"])
        # une excentricité sans barre d'erreur est souvent fixée (e = 0 imposé) : écartée
        if not (abs(p / row.period - 1) < PERIOD_MATCH and 0 <= e < 0.95 and emax > 0):
            continue
        if separation_arcsec(row.ra, row.dec, num(r["ra"]), num(r["dec"])) < EU_MATCH_ARCSEC:
            best = (str(r["target_name"]), e)
    if best is None:
        return None
    name, e = best
    _, ws, _ = orbit.shape_grid(np.array([0.5]))
    return Known(f"exoplanet.eu {name} e={e:.2f}", np.full(len(ws), e), ws, False)


# ------------------------------------------------------------------ ajustements


def detect_cols(ep: orbit.AstroEpochs, per: float, tc: float, shapes: list[tuple[float, float]]):
    return [orbit.edge_on_shape_columns(ep, per, tc, e, w) for e, w in shapes]


def best_dchi2(ep: orbit.AstroEpochs, ref: float, cols: list[np.ndarray]) -> float:
    return max(orbit.fit_orbit(ep, ref, c).delta_chi2 for c in cols)


def random_dchi2(
    ep: orbit.AstroEpochs, ref: float, n: int, seed: int, shapes: list[tuple[float, float]]
) -> np.ndarray:
    rng = np.random.default_rng(seed)
    out = np.empty(n)
    t_mid = float(np.median(ep.t_bjd))
    for k in range(n):
        per = float(np.exp(rng.uniform(math.log(5.0), math.log(1000.0))))
        tc = t_mid + rng.uniform(0, per)
        out[k] = best_dchi2(ep, ref, detect_cols(ep, per, tc, shapes))
    return out


def mass_mj(row: Row, a0: float) -> float:
    return orbit.companion_mass(a0, row.period, row.mstar, row.parallax) / orbit.MSUN_PER_MJUP


def analyse(row: Row, ep: orbit.AstroEpochs, known: Known | None) -> None:
    ref = orbit.year_to_jd(row.ref_epoch)
    # modèle circulaire (comparaison, et détection quand la forme n'est pas connue de Gaia)
    circ = orbit.fit_orbit(ep, ref, orbit.edge_on_shape_columns(ep, row.period, row.t0, 0, 90))
    amp, up95, _ = orbit.edge_on_amplitude(circ)
    row.n_epochs, row.noise_scale = circ.n_used, circ.noise_scale
    row.a0, row.a0_95 = amp, up95
    row.a0_err = math.sqrt(max(float(np.trace(circ.orbit_cov)) / 2, 0.0))
    row.mass_circ_mj = mass_mj(row, amp)

    shapes = [(0.0, 90.0)]
    if known is not None and known.detect:
        shapes = list(zip(known.e.tolist(), known.omega.tolist(), strict=True))
    d = best_dchi2(ep, ref, detect_cols(ep, row.period, row.t0, shapes))
    trials = random_dchi2(ep, ref, N_TRIALS, row.tic, shapes)
    if d >= trials.max():
        trials = np.concatenate([trials, random_dchi2(ep, ref, N_TRIALS_MORE, row.tic + 1, shapes)])
    row.delta_chi2, row.n_trials = d, len(trials)
    row.fap_empirical = float((1 + np.sum(trials >= d)) / (1 + len(trials)))

    if known is not None:
        row.orbit_source = known.source
        fits = orbit.edge_on_shape_fits(
            ep, ref, row.period, row.t0, known.e, known.omega, error_scale=ERR
        )
        post = orbit.amplitude_posterior(fits, np.zeros(len(known.e)))
        safe = post.up95
    else:
        row.orbit_source = "inconnue (loi de Kipping 2013)"
        es, ws, idx = orbit.shape_grid(orbit.E_GRID)
        fits = orbit.edge_on_shape_fits(ep, ref, row.period, row.t0, es, ws, error_scale=ERR)
        lp = np.log(orbit.e_prior_weights(orbit.E_GRID))[idx] - np.log(np.bincount(idx))[idx]
        post = orbit.amplitude_posterior(fits, lp)
        safe = max(
            orbit.amplitude_posterior(fits, np.zeros(len(es)), select=es == ev).up95
            for ev in orbit.E_GRID
            if ev <= E_MAX_SAFE
        )
    row.e_best = float(fits.e[int(np.argmax(fits.delta_chi2))])
    row.a0_post = post.median
    row.mass_mj, row.mass_lo_mj, row.mass_hi_mj = (
        mass_mj(row, post.median),
        mass_mj(row, post.lo),
        mass_mj(row, post.hi),
    )
    row.mass95_mj, row.mass95_safe_mj = mass_mj(row, post.up95), mass_mj(row, safe)
    row.status = "ajusté"


def luminous_check(row: Row) -> None:
    """Éclipse secondaire à toutes les phases dans les courbes TESS (seuil calibré)."""
    th = Thresholds(CTX.thresholds, "vet_tess")
    try:
        lcs, _ = tess_data(CTX, row.tic, with_tpf=False)
    except Exception as exc:
        row.luminous = f"non vérifié ({type(exc).__name__})"
        return
    dur = row.dur_h / 24 if row.dur_h > 0 else 0.1
    if not lcs:
        row.luminous = "non vérifié (pas de courbe TESS)"
        return
    p = prepare(
        lcs, Eph(row.period, row.t0, dur, None, "input"), Thresholds(CTX.thresholds, "detect")
    )
    s = secondary_scan(p.time, p.flux, row.period, row.t0, dur)
    if s is None:
        row.luminous = "non vérifié (moins de 3 orbites couvertes)"
        return
    row.sec_sigma, row.sec_phase = s.sigma, s.phase
    if row.depth_ppm > 0:
        row.sec_depth_ratio = s.depth / (row.depth_ppm * 1e-6)
    row.luminous = "oui" if s.sigma > th.f("secondary_scan_max_sigma") else "non"


def main(limit: int | None, partial: bool = False) -> None:
    out = OUT_PARTIAL if partial else OUT
    rows = select()[:limit]
    print(f"sélection : {len(rows)} TOI", flush=True)
    with ThreadPoolExecutor(3) as ex:
        list(ex.map(identify, rows))
    ids = sorted({r.gaia_id for r in rows if r.gaia_id is not None})
    print(
        f"identifiés : {sum(r.gaia_id is not None for r in rows)} TOI, {len(ids)} étoiles",
        flush=True,
    )
    nss = nss_solutions(ids)
    eu = eu_eccentricities()

    if partial:
        os.environ["EXOHUNTER_OFFLINE"] = "1"  # mesures en cache seulement : absent = « absentes »

    def load(sid: int) -> tuple[int, orbit.AstroEpochs | str]:
        try:
            return sid, astrometry(sid)
        except Exception as exc:  # service ou fichier : la raison est gardée dans le tableau
            return sid, f"{type(exc).__name__}: {exc}"[:150]

    eps: dict[int, orbit.AstroEpochs | str] = {}
    with ThreadPoolExecutor(3) as ex:
        for k, (sid, ep) in enumerate(ex.map(load, ids), 1):
            eps[sid] = ep
            if k % 25 == 0:
                print(f"  mesures par époque : {k}/{len(ids)}", flush=True)
    for row in rows:
        if row.gaia_id is None:
            continue
        sols = nss.get(row.gaia_id, [])
        row.nss = "; ".join(
            f"{s['type']} P={float(s['period']):.2f} j e={float(s['e']):.2f}" for s in sols
        )
        ep = eps[row.gaia_id]
        if isinstance(ep, str):
            row.status = f"mesures absentes ({ep})"
            continue
        known = known_from_nss(sols, row.period) or known_from_eu(eu, row)
        analyse(row, ep, known)
    if partial:
        os.environ.pop("EXOHUNTER_OFFLINE", None)
    hints = [r for r in rows if r.status == "ajusté" and r.fap_empirical <= FAP_CHECK_LUMINOUS]
    print(f"compagnon lumineux ? courbes TESS de {len(hints)} TOI", flush=True)
    for r in hints:
        luminous_check(r)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", newline="") as fh:
        fields = list(asdict(rows[0]))
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        for row in rows:
            w.writerow({k: v for k, v in asdict(row).items() if k in fields})
    print(f"écrit : {out.relative_to(CTX.root)}")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--partiel"]
    main(int(args[0]) if args else None, partial="--partiel" in sys.argv[1:])
