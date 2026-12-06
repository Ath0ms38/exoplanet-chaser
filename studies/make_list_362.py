"""Rebuild the list of the 362 new Gaia DR4 transit candidates (Binnenfeld et al. 2026).

The paper (Sect. 2): the table gaiadr4.vari_planetary_transit holds 1,007 sources, including all
448 of the "new candidates" group; the others are in the appendix table tab:master_df_summary
(436 known planets + 355 previously reported candidates, 232 of which are missing from the transit
table). The 86 excluded sources are in tab:false_positives. So:
362 = vari_planetary_transit - tab:master_df_summary - tab:false_positives.

Inputs: the paper's LaTeX source (data/raw/arxiv/2612.03385/, checksum in meta.json) and the cached
vari_planetary_transit list (campaign gaia_dr4_transits).
Output: data/reference/gaia_dr4_new_362.csv (column source_id). The script fails unless the counts
come out to exactly 436 + 355 = 791, 86 and 362.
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
ID_2 = re.compile(r"&\s*\d+\s*&\s*(\d{15,19})\s*&")  # second column of a double row


def ids_between(text: str, start: str, end: str) -> set[int]:
    a = text.index(start)
    b = text.index(end, a)
    block = text[a:b]
    return {int(x) for x in ID.findall(block)} | {int(x) for x in ID_2.findall(block)}


def main() -> None:
    tex = TEX.read_text()
    known = ids_between(tex, r"\label{appendix_table_planets}", r"\section{Sources excluded")
    excluded = ids_between(tex, r"\label{app:spectroscopic_false_positives}", r"\end{tabular}")
    print(f"tab:master_df_summary : {len(known)} sources (expected 791 = 436 + 355)")
    print(f"tab:false_positives   : {len(excluded)} sources (expected 86)")
    files = [p for p in glob.glob(str(TRANSITS / "*.vot"))]
    if len(files) != 1:
        raise SystemExit(f"vari_planetary_transit list not found or ambiguous : {files}")
    tab = Table.read(files[0])
    col = next(c for c in tab.colnames if c.lower() == "source_id")
    transit = {int(x) for x in tab[col]}
    print(f"vari_planetary_transit : {len(transit)} sources (expected 1007)")
    in_table = known & transit
    print(
        f"  of which known group present in the table: {len(in_table)} (expected 791 - 232 = 559)"
    )
    new = transit - known
    print(
        f"new-candidates group: {len(new)} (expected 448); excluded outside this group: "
        f"{len(excluded - new)}"
    )
    final = sorted(new - excluded)
    print(f"kept: {len(final)} (expected 362)")
    checks = (len(known), len(excluded), len(transit), len(new), len(final))
    if checks != (791, 86, 1007, 448, 362):
        raise SystemExit(f"unexpected counts {checks}: list NOT written")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("source_id\n" + "".join(f"{s}\n" for s in final))
    print(f"written: {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
