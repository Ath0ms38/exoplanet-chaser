"""Compare la vérification rapide des 362 avec le travail public de shikharsehgal1
(github.com/shikharsehgal1/tess-gaia-dr4-candidates, état du 6 décembre 2026, copie locale passée
en argument : dossier contenant gaia_tess_summary.csv, gaia_tess_final.csv, ctoi_candidates.csv).

Pour chaque candidat que TESS voit à la période Gaia (alias ×1, ×1/2 ou ×2) : examiné par eux ?
retenu ? Les candidats vus par TESS qu'ils n'ont pas examinés ou pas retenus sont listés, avec
les indices de binaire (alias ×2, profondeur, pair/impair, éclipse secondaire).
"""

from __future__ import annotations

import csv
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OURS = ROOT / "reports/gaia362_verification_rapide.csv"
THEIR_KEPT = {106734003, 67326516, 343804430, 210523180, 339045240, 445282089, 462737661}
THEIR_DROPPED = {
    365662265: "vitesses Gaia : compagnon stellaire",
    323979120: "rasant, en V, FPP 0,94",
    263494778: "densité stellaire 5× fausse",
    86898565: "déjà dans RAVEN",
    41203815: "mélange avec une voisine",
    107768284: "un seul secteur utilisable",
}


def tics(path: Path) -> set[int]:
    out = set()
    for r in csv.DictReader(path.open()):
        try:
            out.add(int(float(r["tic"])))
        except (KeyError, ValueError):
            continue
    return out


def f(x: str | None) -> float:
    try:
        return float(x)  # type: ignore[arg-type]
    except (TypeError, ValueError):
        return math.nan


def main(their_dir: Path) -> None:
    examined = tics(their_dir / "gaia_tess_summary.csv")
    final = tics(their_dir / "gaia_tess_final.csv") | tics(their_dir / "ctoi_candidates.csv")
    rows = list(csv.DictReader(OURS.open()))
    seen = [r for r in rows if r["status"] == "vu par TESS"]
    ours_tics = {int(float(r["tic"])) for r in rows if r.get("tic")}
    print(
        f"nos statuts : { {s: sum(r['status'] == s for r in rows) for s in sorted({r['status'] for r in rows})} }"
    )
    print(
        f"vus par TESS : {len(seen)} (alias ×1 : {sum(f(r['alias']) == 1 for r in seen)}) ; "
        f"eux : {len(examined)} examinés, {len(final)} dans leur liste finale, 7 retenus"
    )
    print(
        f"leurs 7 retenus dans nos 362 : {len(THEIR_KEPT & ours_tics)} ; vus par TESS chez nous : "
        f"{sorted(THEIR_KEPT & {int(float(r['tic'])) for r in seen})}"
    )
    for t in sorted(THEIR_KEPT - {int(float(r["tic"])) for r in seen}):
        r = next((r for r in rows if r.get("tic") and int(float(r["tic"])) == t), None)
        print(
            f"  leur {t} : chez nous {r['status'] if r else 'absent des 362'}"
            + (
                f" (SNR {f(r.get('tess_snr')):.1f}, attendu {f(r.get('snr_expected')):.0f})"
                if r
                else ""
            )
        )
    print("\nvus par TESS chez nous, non retenus par eux :")
    for r in sorted(seen, key=lambda r: -f(r["tess_snr"])):
        t = int(float(r["tic"]))
        if t in THEIR_KEPT:
            continue
        where = (
            ("rejeté : " + THEIR_DROPPED[t])
            if t in THEIR_DROPPED
            else (
                "dans leur liste finale"
                if t in final
                else ("examiné, écarté" if t in examined else "NON EXAMINÉ")
            )
        )
        flags = []
        if f(r["alias"]) == 2.0:
            flags.append("période ×2 (binaire probable)")
        if f(r["tess_depth_ppm"]) > 30000:
            flags.append("profond > 3 %")
        if r.get("odd_even") == "fail":
            flags.append("pair/impair")
        if r.get("secondary") == "oui":
            flags.append("éclipse secondaire")
        print(
            f"  TIC {t:>10} G={f(r['g_mag']):4.1f} P={f(r['tess_period']):8.4f} (×{r['alias']}) "
            f"SNR={f(r['tess_snr']):5.1f} prof.={f(r['tess_depth_ppm']):6.0f} ppm (Gaia {f(r['gaia_depth_ppm']):5.0f}) "
            f"| {where} | {', '.join(flags) or 'aucun indice de binaire'}"
        )


if __name__ == "__main__":
    main(Path(sys.argv[1]))
