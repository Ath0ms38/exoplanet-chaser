"""Contrôle 6 : binaires à éclipses TESS (Prša et al. 2022) dont l'étoile principale a une orbite
spectroscopique Gaia DR4 (SB1). L'orbite en vitesse donne la taille de l'orbite de l'étoile,
a₁ sin i = K √(1 − e²) P / 2π ; l'éclipse donne i ≈ 90° et l'instant de conjonction ; avec la
parallaxe, cela prédit le mouvement a₀ que notre méthode doit mesurer dans l'astrométrie par
époque, indépendante des vitesses. Compagnon peu lumineux : SB1 (une seule raie), éclipse
secondaire peu profonde. Un compagnon lumineux réduit a₀ mesuré (photocentre)."""

from __future__ import annotations

import io
import itertools
import math
import sys
from concurrent.futures import ThreadPoolExecutor

import numpy as np
from astropy.table import Table
from check1_single_stars import astrometry
from common import CTX, adql

from exohunter.registry.crossmatch import separation_arcsec
from exohunter.vet_gaia import orbit

AU_KM = 1.495978707e8
BTJD_OFFSET = (
    2457000.0  # catalogue Prša : BJD0 donné en BJD − 2 457 000 (vérifié dans la description)
)
SB1_QUERY = (
    "SELECT TOP 200000 n.source_id, n.period, n.period_error, n.eccentricity, n.arg_periastron, "
    "n.semi_amplitude_primary, n.semi_amplitude_primary_error, g.ra, g.dec, g.parallax, "
    "g.parallax_error, g.phot_g_mean_mag, g.ref_epoch, g.ruwe, "
    "n.semi_amplitude_primary * n.period * SQRT(1 - n.eccentricity * n.eccentricity) * 86400 "
    f"/ (2 * PI() * {AU_KM}) * g.parallax AS a0_pred "
    "FROM gaiadr4.nss_two_body_orbit AS n JOIN gaiadr4.gaia_source AS g ON n.source_id = g.source_id "
    "WHERE n.solution_type = 'SB1' AND g.parallax > 0 AND n.period > 3 "
    "AND n.semi_amplitude_primary * n.period * SQRT(1 - n.eccentricity * n.eccentricity) * 86400 "
    f"/ (2 * PI() * {AU_KM}) * g.parallax > 0.03"
)
MAX_DEPTH_RATIO = 0.2  # éclipse secondaire / primaire : compagnon peu lumineux
MAX_MORPH = 0.5  # binaires détachées


def tess_ebs() -> Table:
    key = "full"

    def fetch() -> bytes:
        from astroquery.vizier import Vizier

        t = Vizier(
            row_limit=-1, columns=["**"], vizier_server="vizier.cfa.harvard.edu"
        ).get_catalogs("J/ApJS/258/16")["J/ApJS/258/16/tess-ebs"]
        buf = io.BytesIO()
        Table(t, masked=True).write(buf, format="votable")
        return buf.getvalue()

    cached = CTX.cache.get_or_fetch(
        "vizier", "J_ApJS_258_16_full", key, "vot", fetch, {"catalog": "J/ApJS/258/16"}
    )
    return Table.read(io.BytesIO(cached.read_bytes()), format="votable")


def f(x: object) -> float:
    try:
        v = float(x)  # type: ignore[arg-type]
    except (TypeError, ValueError):
        return math.nan
    return v if math.isfinite(v) else math.nan


def matches() -> list[dict[str, float]]:
    ebs = tess_ebs()
    # le service plafonne à 50 000 lignes : requête découpée par tranches de source_id
    edges = np.linspace(0, 6.92e18, 17).astype(np.int64)
    parts = []
    for lo, hi in itertools.pairwise(edges):
        t = adql(SB1_QUERY + f" AND n.source_id >= {lo} AND n.source_id < {hi}", "study_check6_sb1")
        if len(t) >= 50000:
            raise RuntimeError("tranche plafonnée : découper davantage")
        parts.append(t)
    from astropy.table import vstack

    sb1 = vstack(parts)
    print(f"binaires TESS : {len(ebs)} ; orbites SB1 DR4 avec a₀ prédit > 0,03 mas : {len(sb1)}")
    sb_ra, sb_dec = np.asarray(sb1["ra"], float), np.asarray(sb1["dec"], float)
    out = []
    for e in ebs:
        ra, dec = f(e["RAJ2000"]), f(e["DEJ2000"])
        dt = 17.5  # J2000 → J2017,5 (années)
        pmra, pmde = f(e["pmRA"]), f(e["pmDE"])
        if math.isfinite(pmra) and math.isfinite(pmde):
            dec += pmde * dt / 3.6e6
            ra += pmra * dt / 3.6e6 / math.cos(math.radians(dec))
        near = np.nonzero(
            (np.abs(sb_dec - dec) < 5 / 3600)
            & (np.abs((sb_ra - ra + 180) % 360 - 180) * math.cos(math.radians(dec)) < 5 / 3600)
        )[0]
        for k in near:
            s = sb1[k]
            per = f(e["Per"])
            if (
                separation_arcsec(ra, dec, f(s["ra"]), f(s["dec"])) > 3
                or not abs(f(s["period"]) / per - 1) < 0.01
            ):
                continue
            dp, ds = f(e["Dp-2g"]), f(e["Ds-2g"])
            out.append(
                {
                    "tic": int(e["TIC"]),
                    "source_id": int(s["source_id"]),
                    "period": per,
                    "t0": f(e["BJD0"]) + BTJD_OFFSET,
                    "morph": f(e["Morph"]),
                    "depth_ratio": ds / dp if dp > 0 and math.isfinite(ds) else 0.0,
                    "e": f(s["eccentricity"]),
                    "omega": f(s["arg_periastron"]),
                    "a0_pred": f(s["a0_pred"]),
                    "a0_pred_err": f(s["a0_pred"])
                    * math.hypot(
                        f(s["semi_amplitude_primary_error"]) / f(s["semi_amplitude_primary"]),
                        f(s["parallax_error"]) / f(s["parallax"]),
                    ),
                    "g": f(s["phot_g_mean_mag"]),
                    "ref_epoch": f(s["ref_epoch"]),
                    "ruwe": f(s["ruwe"]),
                }
            )
    return out


def analyse(m: dict[str, float], ep: orbit.AstroEpochs) -> dict[str, float]:
    ref = orbit.year_to_jd(m["ref_epoch"])
    per, tc = m["period"], m["t0"]
    out: dict[str, float] = {}
    circ = orbit.edge_on_shape_fits(ep, ref, per, tc, np.zeros(1), np.full(1, 90.0))
    post = orbit.amplitude_posterior(circ, np.zeros(1))
    out |= {"circ_med": post.median, "circ_lo": post.lo, "circ_hi": post.hi, "circ_95": post.up95}
    out["dchi2_circ"] = float(circ.delta_chi2[0])
    es, ws, idx = orbit.shape_grid(orbit.E_GRID)
    grid = orbit.edge_on_shape_fits(ep, ref, per, tc, es, ws)
    lp = np.log(orbit.e_prior_weights(orbit.E_GRID))[idx] - np.log(np.bincount(idx))[idx]
    post = orbit.amplitude_posterior(grid, lp)
    out |= {"grid_med": post.median, "grid_lo": post.lo, "grid_hi": post.hi, "grid_95": post.up95}
    out["grid_safe"] = max(
        orbit.amplitude_posterior(grid, np.zeros(len(es)), select=es == ev).up95
        for ev in orbit.E_GRID
        if ev <= 0.5
    )
    out["grid_e_best"] = float(grid.e[int(np.argmax(grid.delta_chi2))])
    e, w = m["e"], m["omega"]
    known = orbit.edge_on_shape_fits(ep, ref, per, tc, np.array([e, e]), np.array([w, w + 180]))
    post = orbit.amplitude_posterior(known, np.zeros(2))
    out |= {
        "known_med": post.median,
        "known_lo": post.lo,
        "known_hi": post.hi,
        "known_95": post.up95,
    }
    out["dchi2_w"], out["dchi2_w180"] = float(known.delta_chi2[0]), float(known.delta_chi2[1])
    out["noise_scale"] = known.noise_scale
    return out


def report(rows: list[dict[str, float]]) -> None:
    print(f"\nétoiles analysées : {len(rows)}")
    for label, sel in (
        ("toutes", lambda r: True),
        ("e < 0,1", lambda r: r["e"] < 0.1),
        ("e ≥ 0,1", lambda r: r["e"] >= 0.1),
    ):
        rs = [r for r in rows if sel(r)]
        if not rs:
            continue
        print(f"\n{label} ({len(rs)} étoiles)")
        print(
            "| méthode | médiane mesuré / prédit | prédit dans l'intervalle 68 % | prédit ≤ borne 95 % |"
        )
        print("|---|---|---|---|")
        for meth, name in (
            ("circ", "circulaire"),
            ("grid", "forme inconnue (grille)"),
            ("known", "forme Gaia SB1"),
        ):
            ratio = np.median([r[f"{meth}_med"] / r["a0_pred"] for r in rs])
            in68 = np.mean([r[f"{meth}_lo"] <= r["a0_pred"] <= r[f"{meth}_hi"] for r in rs])
            le95 = np.mean([r["a0_pred"] <= r[f"{meth}_95"] for r in rs])
            print(f"| {name} | {ratio:.2f} | {in68:.0%} | {le95:.0%} |")
        safe = np.mean([r["a0_pred"] <= r["grid_safe"] for r in rs])
        print(f"| borne sûre (pire e ≤ 0,5) | | | {safe:.0%} |")
    decided = [r for r in rows if r["e"] >= 0.1 and abs(r["dchi2_w"] - r["dchi2_w180"]) > 9]
    n_as_is = sum(r["dchi2_w"] > r["dchi2_w180"] for r in decided)
    print(
        f"\nconvention de ω (SB1) : {len(decided)} étoiles tranchées (e ≥ 0,1, Δχ² d'écart > 9) ; "
        f"ω tel quel meilleur : {n_as_is}, ω + 180° meilleur : {len(decided) - n_as_is}"
    )


def main(download: bool) -> None:
    ms = matches()
    keep = [m for m in ms if m["morph"] < MAX_MORPH and m["depth_ratio"] < MAX_DEPTH_RATIO]
    print(f"appariées : {len(ms)} ; détachées, compagnon peu lumineux : {len(keep)}", flush=True)
    if download:

        def load(m: dict[str, float]) -> None:
            try:
                astrometry(int(m["source_id"]))
            except Exception as exc:
                print(f"  {int(m['source_id'])} : {type(exc).__name__}", flush=True)

        with ThreadPoolExecutor(2) as ex:
            for k, _ in enumerate(ex.map(load, keep), 1):
                if k % 10 == 0:
                    print(f"  téléchargées : {k}/{len(keep)}", flush=True)
        return
    import os

    os.environ["EXOHUNTER_OFFLINE"] = "1"
    rows = []
    for m in keep:
        try:
            ep = astrometry(int(m["source_id"]))
        except Exception:
            continue
        rows.append(m | analyse(m, ep))
    report(rows)
    out = CTX.root / "reports/controle6_binaires_sb1.csv"
    if rows:
        import csv

        with out.open("w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
        print(f"\nécrit : {out.relative_to(CTX.root)}")


if __name__ == "__main__":
    main(download="--telecharger" in sys.argv[1:])
