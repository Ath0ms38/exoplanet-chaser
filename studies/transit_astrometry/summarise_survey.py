"""Résumé du relevé TOI : tableaux générés à partir de reports/releve_toi_astrometrie.csv.

Écrit reports/releve_toi_astrometrie.md (tous les nombres viennent du fichier CSV).
"""

from __future__ import annotations

import csv
import math
import sys
from collections import Counter, defaultdict

from common import CTX

PARTIAL = "--partiel" in sys.argv[1:]  # résumé provisoire, relevé en cours
SUFFIX = "_partiel" if PARTIAL else ""
CSV = CTX.root / f"reports/releve_toi_astrometrie{SUFFIX}.csv"
OUT = CTX.root / f"reports/releve_toi_astrometrie{SUFFIX}.md"
STELLAR_MJ = 80.0  # au-delà : compagnon stellaire (limite de combustion de l'hydrogène ≈ 0,075 M☉)
BD_MJ = 13.0


def f(x: str) -> float:
    try:
        return float(x)
    except ValueError:
        return math.nan


def lum(r: dict[str, str]) -> str:
    if not r["luminous"]:
        return "—"
    if r["luminous"] in ("oui", "non"):
        return (
            f"{r['luminous']} ({f(r['sec_sigma']):.0f} ; {f(r['sec_phase']):.2f} ; "
            f"{f(r['sec_depth_ratio']):.2f})"
        )
    return r["luminous"]


def main() -> None:
    rows = list(csv.DictReader(CSV.open()))
    fitted = [r for r in rows if r["status"] == "ajusté"]
    # Significatif : Δχ² au-dessus de tous les essais au hasard (2 200 essais → FAP ≤ 1/2 201).
    sig = [r for r in fitted if f(r["fap_empirical"]) <= 1 / 2000]
    lines = [
        "# Relevé : astrométrie Gaia DR4 guidée par le transit, TOI d'ExoFOP",
        "",
        *(
            [
                "**Résultat provisoire** : relevé en cours, étoiles déjà téléchargées seulement.",
                "",
            ]
            if PARTIAL
            else []
        ),
        "Généré par `studies/transit_astrometry/summarise_survey.py` depuis "
        f"`{CSV.relative_to(CTX.root)}` (méthode : `reports/faisabilite_astrometrie_transit.md`).",
        "",
        f"- TOI sélectionnés : {len(rows)} ; ajustés : {len(fitted)}.",
    ]
    for status, n in Counter(
        r["status"].split(" (")[0] for r in rows if r["status"] != "ajusté"
    ).items():
        lines.append(f"- {status} : {n}")
    lines += [
        f"- Signal significatif (orbite au transit au-dessus de tous les essais au hasard, "
        f"probabilité de fausse alarme ≤ 1/2 000) : **{len(sig)}**. Fausses alarmes attendues "
        f"sur {len(fitted)} essais à ce seuil : environ {len(fitted) / 2000:.1f}.",
        "- Forme de l'orbite : "
        + " ; ".join(
            f"{k} : {n}"
            for k, n in Counter(r["orbit_source"].split(" ")[0] for r in fitted).most_common()
        )
        + " (Gaia : orbite DR4 publiée à la période du transit ; exoplanet.eu : excentricité "
        "publiée ; inconnue : loi d'excentricité de Kipping 2013).",
        "",
        "## Par statut ExoFOP (TFOPWG)",
        "",
        "Masse limite « sûre » : borne à 95 % pour la pire excentricité jusqu'à 0,5 quand la "
        "forme de l'orbite est inconnue.",
        "",
        "| statut | ajustés | signal significatif | masse limite sûre < 13 MJ | < 80 MJ (pas une étoile) |",
        "|---|---|---|---|---|",
    ]
    by = defaultdict(list)
    for r in fitted:
        by[r["disposition"] or "—"].append(r)
    for disp, rs in sorted(by.items(), key=lambda kv: -len(kv[1])):
        n_sig = sum(f(r["fap_empirical"]) <= 1 / 2000 for r in rs)
        n_bd = sum(f(r["mass95_safe_mj"]) < BD_MJ for r in rs)
        n_st = sum(f(r["mass95_safe_mj"]) < STELLAR_MJ for r in rs)
        lines.append(f"| {disp} | {len(rs)} | {n_sig} | {n_bd} | {n_st} |")
    lines += [
        "",
        "## Signaux significatifs",
        "",
        "M : médiane et intervalle à 68 % (mélange des formes d'orbite) ; M circ. : modèle "
        "circulaire seul ; e : forme la mieux ajustée.",
        "",
        "Compagnon lumineux : éclipse secondaire répétée dans TESS, à une phase quelconque "
        "(significativité > seuil calibré) ; la masse « compagnon sombre » ne vaut alors pas.",
        "",
        "| TOI | statut | Gaia DR4 | G | RUWE | P (j) | Δχ² | essais | forme de l'orbite | e | "
        "M circ. (MJ) | M (MJ) | compagnon lumineux (σ ; phase ; prof. sec./prim.) | "
        "orbites DR4 publiées |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for r in sorted(sig, key=lambda r: -f(r["delta_chi2"])):
        lines.append(
            f"| {r['toi']} | {r['disposition'] or '—'} | {r['gaia_id']} | {f(r['g_mag']):.1f} | "
            f"{f(r['ruwe']):.2f} | {f(r['period']):.2f} | {f(r['delta_chi2']):.1f} | "
            f"{r['n_trials']} | {r['orbit_source']} | {f(r['e_best']):.2f} | "
            f"{f(r['mass_circ_mj']):.0f} | {f(r['mass_mj']):.0f} "
            f"({f(r['mass_lo_mj']):.0f}–{f(r['mass_hi_mj']):.0f}) | {lum(r)} | {r['nss'] or '—'} |"
        )
    lines += [
        "",
        "## À lire avec prudence",
        "",
        "- Orbite vue par la tranche ; masse pour un compagnon sombre (une compagne lumineuse "
        "réduit le mouvement du photocentre : masse sous-estimée). Les bornes « pas une étoile » "
        "supposent elles aussi un compagnon sombre ; une compagne lumineuse se trahit en général "
        "par une éclipse secondaire, cherchée seulement pour les TOI avec un indice de mouvement.",
        "- Erreurs multipliées par 2, facteur mesuré sur 146 binaires à éclipses réelles "
        "(`reports/controle6_binaires_sb1.csv`) : sans lui, les bornes à 95 % n'étaient vraies "
        "que dans 84 % des cas.",
        "- Sans signal, la forme « la mieux ajustée » et la masse médiane n'ont pas de sens (le "
        "bruit favorise les orbites très allongées) : seules les bornes comptent.",
        "- Orbites Gaia purement astrométriques : ω connu à 180° près ; les deux orientations "
        "sont gardées et pondérées par les mesures.",
        "- Masse de l'étoile : ExoFOP (1 M☉ supposée si absente, colonne `mstar_assumed`).",
        "- Un signal significatif dit que l'étoile bouge à la période du transit ; il ne dit pas "
        "à lui seul que l'objet en transit en est la cause (un autre compagnon de même période "
        "est peu probable mais possible).",
    ]
    OUT.write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
