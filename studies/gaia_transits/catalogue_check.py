"""Recherche large d'une étoile dans les catalogues publics (le candidat est-il déjà connu ?).

- SIMBAD (miroir de Harvard ; le site du CDS renvoie une erreur le 6 décembre 2026), cône de 30″ ;
- VizieR (miroir de Harvard) : tous les catalogues ayant une source à moins de RADIUS″ ;
- Gaia DR4 : binaires à éclipses, classification de variabilité, orbites NSS, liste des candidats ;
- ExoFOP : fiche de la cible (TOI, CTOI, observations de suivi, notes).
Usage : python catalogue_check.py TIC SOURCE_ID RA DEC (degrés, époque Gaia DR4).
"""

from __future__ import annotations

import json
import sys
import sys as _s
from pathlib import Path as _P

import httpx

_s.path.insert(0, str(_P(__file__).resolve().parents[1] / "transit_astrometry"))
from common import CTX, adql

from exohunter.ingest.tap import USER_AGENT

RADIUS = 10.0
SIMBAD_TAP = "https://simbad.cfa.harvard.edu/simbad/sim-tap/sync"
VIZIER = "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv"
HEAD = {"User-Agent": USER_AGENT}


def get(url: str, params: dict[str, str], product: str, key: str) -> bytes:
    def fetch() -> bytes:
        r = httpx.get(url, params=params, headers=HEAD, timeout=300, follow_redirects=True)
        r.raise_for_status()
        return r.content

    return CTX.cache.get_or_fetch(
        "catalogues", product, key, "txt", fetch, {"url": url, "params": params}
    ).read_bytes()


def main(tic: int, sid: int, ra: float, dec: float) -> None:
    key = f"{tic}"
    print(f"=== TIC {tic} / Gaia DR4 {sid} ({ra:.5f}, {dec:+.5f})")
    # SIMBAD
    q = (
        "SELECT TOP 20 main_id, otype, sp_type, DISTANCE(POINT('ICRS', ra, dec), "
        f"POINT('ICRS', {ra}, {dec}))*3600 AS sep FROM basic WHERE 1 = CONTAINS(POINT('ICRS', ra, dec), "
        f"CIRCLE('ICRS', {ra}, {dec}, {30 / 3600})) ORDER BY sep"
    )
    try:
        txt = get(
            SIMBAD_TAP,
            {"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": q},
            "simbad_cone",
            key,
        ).decode()
        print("SIMBAD (30″) :\n  " + "\n  ".join(txt.strip().splitlines()))
    except Exception as exc:
        print(f"SIMBAD : erreur {type(exc).__name__}: {exc}"[:300])
    # VizieR, tous catalogues
    try:
        txt = get(
            VIZIER,
            {
                "-c": f"{ra} {dec:+}",
                "-c.rs": str(RADIUS),
                "-out.max": "5",
                "-meta": "",
                "-source": "*",
            },
            "vizier_all",
            key,
        ).decode(errors="replace")
        cats = [
            ln
            for ln in txt.splitlines()
            if ln.startswith("#RESOURCE") or ln.startswith("#Name") or ln.startswith("#Title")
        ]
        names = [ln.split(":", 1)[1].strip() for ln in cats if ln.startswith("#Name")]
        titles = [ln.split(":", 1)[1].strip() for ln in cats if ln.startswith("#Title")]
        print(f"VizieR ({RADIUS:.0f}″) : {len(names)} catalogue(s)")
        for n, t in zip(names, titles, strict=False):
            print(f"  {n:22s} {t[:110]}")
    except Exception as exc:
        print(f"VizieR : erreur {type(exc).__name__}: {exc}"[:300])
    # Gaia DR4
    for table, cols in (
        ("gaiadr4.vari_eclipsing_binary", "*"),
        ("gaiadr4.vari_classifier_result", "*"),
        ("gaiadr4.nss_two_body_orbit", "solution_type, period, significance"),
        (
            "gaiadr4.gaia_exoplanet_candidates",
            "gaia_candidate_id, known_system, origin, solution_type, comments",
        ),
    ):
        try:
            t = adql(
                f"SELECT {cols} FROM {table} WHERE source_id = {sid}",
                f"study_catalogue_{table.split('.')[1]}",
            )
            print(
                f"Gaia {table.split('.')[1]} : {len(t)} ligne(s)"
                + ("" if not len(t) else " → " + str(dict(t[0]))[:400])
            )
        except Exception as exc:
            print(f"Gaia {table} : erreur {type(exc).__name__}: {str(exc)[:200]}")
    # ExoFOP
    try:
        js = json.loads(
            get(
                "https://exofop.ipac.caltech.edu/tess/target.php",
                {"id": str(tic), "json": ""},
                "exofop_target",
                key,
            )
        )
        summary = {
            k: (len(v) if isinstance(v, list) else v)
            for k, v in js.items()
            if k not in ("basic_info", "coordinates", "magnitudes", "stellar_parameters")
        }
        print(f"ExoFOP fiche TIC {tic} : {summary}")
        for k in ("tois", "ctois", "imaging", "spectroscopy", "time_series", "notes", "tags"):
            if js.get(k):
                print(f"  {k}: {str(js[k])[:400]}")
    except Exception as exc:
        print(f"ExoFOP : erreur {type(exc).__name__}: {str(exc)[:200]}")


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]))
