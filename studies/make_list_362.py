"""Reconstitue la liste des 362 nouveaux candidats de transit Gaia DR4 (Binnenfeld et al. 2026).

L'article (Sect. 2) : la table gaiadr4.vari_planetary_transit contient 1 007 sources, dont toutes
les 448 du groupe « nouveaux candidats » ; les autres sont dans la table d'annexe
tab:master_df_summary (436 planètes connues + 355 candidats déjà signalés, dont 232 absentes de la
table de transit). Les 86 exclues sont dans tab:false_positives. Donc :
362 = vari_planetary_transit − tab:master_df_summary − tab:false_positives.

Entrées : source LaTeX de l'article (data/raw/arxiv/2612.03385/, empreinte dans meta.json) et la
liste de vari_planetary_transit en cache (campagne gaia_dr4_transits).
Sortie : data/reference/gaia_dr4_new_362.csv (colonne source_id). Le script échoue si les comptes
ne redonnent pas exactement 436 + 355 = 791, 86 et 362.
"""

from __future__ import annotations

import glob
import re
from pathlib import Path

from astropy.table import Table

ROOT = Path(__file__).resolve().parents[1]
TEX = ROOT / "data/raw/arxiv/2612.03385/aa62746-26.tex"
TRANSITS = ROOT / "data/raw/gaia/campaign_gaia_dr4_transits"
OUT = ROOT / "data/reference/gaia_dr4_new_362.csv"
ID = re.compile(r"^\s*\d+\s*&\s*(\d{15,19})\s*&", re.M)
ID_2 = re.compile(r"&\s*\d+\s*&\s*(\d{15,19})\s*&")  # deuxième colonne d'une ligne double


def ids_between(text: str, start: str, end: str) -> set[int]:
    a = text.index(start)
    b = text.index(end, a)
    block = text[a:b]
    return {int(x) for x in ID.findall(block)} | {int(x) for x in ID_2.findall(block)}


def main() -> None:
    tex = TEX.read_text()
    known = ids_between(tex, r"\label{appendix_table_planets}", r"\section{Sources excluded")
    excluded = ids_between(tex, r"\label{app:spectroscopic_false_positives}", r"\end{tabular}")
    print(f"tab:master_df_summary : {len(known)} sources (attendu 791 = 436 + 355)")
    print(f"tab:false_positives   : {len(excluded)} sources (attendu 86)")
    files = [p for p in glob.glob(str(TRANSITS / "*.vot"))]
    if len(files) != 1:
        raise SystemExit(f"liste vari_planetary_transit introuvable ou ambiguë : {files}")
    tab = Table.read(files[0])
    col = next(c for c in tab.colnames if c.lower() == "source_id")
    transit = {int(x) for x in tab[col]}
    print(f"vari_planetary_transit : {len(transit)} sources (attendu 1007)")
    in_table = known & transit
    print(f"  dont groupe connu présent dans la table : {len(in_table)} (attendu 791 − 232 = 559)")
    new = transit - known
    print(
        f"groupe nouveaux candidats : {len(new)} (attendu 448) ; exclues hors de ce groupe : "
        f"{len(excluded - new)}"
    )
    final = sorted(new - excluded)
    print(f"retenus : {len(final)} (attendu 362)")
    checks = (len(known), len(excluded), len(transit), len(new), len(final))
    if checks != (791, 86, 1007, 448, 362):
        raise SystemExit(f"comptes inattendus {checks} : liste NON écrite")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("source_id\n" + "".join(f"{s}\n" for s in final))
    print(f"écrit : {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
