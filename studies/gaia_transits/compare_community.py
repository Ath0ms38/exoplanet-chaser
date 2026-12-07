"""Compare our quick check of the 362 with the public work of shikharsehgal1
(github.com/shikharsehgal1/tess-gaia-dr4-candidates, state of 6 December 2026, local copy passed
as argument: a folder containing gaia_tess_summary.csv, gaia_tess_final.csv, ctoi_candidates.csv).

For each candidate that TESS sees at the Gaia period (alias ×1, ×1/2 or ×2): did they examine it?
Did they keep it? Candidates seen by TESS that they did not examine or did not keep are listed,
with binary hints (alias ×2, depth, odd/even, secondary eclipse).

With a folder argument, the membership of every TIC in their three files (and the alias factor of
their best period) is also written to REFERENCE, so that the selection of the stars sent to the
full pipeline (`selected_for_full_vetting`) can be reproduced without their files.
Usage: python compare_community.py [FOLDER]
"""

from __future__ import annotations

import csv
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OURS = ROOT / "reports/gaia362_quick_tess_check.csv"
REFERENCE = ROOT / "data/reference/community_shikharsehgal1_2026-12-06.csv"
SOURCE = (
    "github.com/shikharsehgal1/tess-gaia-dr4-candidates, commit 2bf46d3 (2026-12-06T01:28:30Z), "
    "files gaia_tess_summary.csv, gaia_tess_final.csv, ctoi_candidates.csv (unchanged up to "
    "commit 529d09a, 2026-12-07T00:49:13Z, whose changes are limited to submission/)"
)
# The 7 candidates of their paper (submission/paper.tex, commit 529d09a).
THEIR_KEPT = {106734003, 67326516, 343804430, 210523180, 339045240, 445282089, 462737661}
THEIR_DROPPED = {
    365662265: "Gaia velocities: stellar companion",
    323979120: "grazing, V-shaped, FPP 0.94",
    263494778: "stellar density off by 5×",
    86898565: "already in RAVEN",
    41203815: "blended with a neighbour",
    107768284: "only one usable sector",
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


def write_reference(their_dir: Path) -> None:
    summary = {
        int(float(r["tic"])): r
        for r in csv.DictReader((their_dir / "gaia_tess_summary.csv").open())
    }
    final = tics(their_dir / "gaia_tess_final.csv")
    kept = tics(their_dir / "ctoi_candidates.csv")
    with REFERENCE.open("w", newline="") as fh:
        fh.write(f"# source: {SOURCE}\n")
        w = csv.writer(fh)
        w.writerow(
            ["tic", "examined", "in_final_list", "in_ctoi_list", "kept_in_paper", "best_alias"]
        )
        for t in sorted(set(summary) | final | kept | THEIR_KEPT):
            alias = summary[t].get("bk", "") if t in summary else ""
            w.writerow(
                [t, int(t in summary), int(t in final), int(t in kept), int(t in THEIR_KEPT), alias]
            )
    print(f"written: {REFERENCE.relative_to(ROOT)}")


def read_reference() -> dict[int, dict[str, str]]:
    lines = [ln for ln in REFERENCE.read_text().splitlines() if not ln.startswith("#")]
    return {int(r["tic"]): r for r in csv.DictReader(lines)}


def selected_for_full_vetting() -> list[dict[str, str]]:
    """Stars sent to the full pipeline: seen by TESS at exactly the Gaia period (alias ×1) in our
    quick check, odd/even "pass" and no secondary eclipse in our quick check, also found at the
    Gaia period by the other analysis (best alias ×1), examined there but neither in its final
    list nor in its CTOI list."""
    ref = read_reference()
    out = []
    for r in csv.DictReader(OURS.open()):
        if r["status"] != "seen by TESS" or f(r["alias"]) != 1.0:
            continue
        if r.get("odd_even") != "pass" or r.get("secondary") != "no":
            continue
        x = ref.get(int(float(r["tic"])))
        if (
            x is None
            or x["examined"] != "1"
            or x["in_final_list"] == "1"
            or x["in_ctoi_list"] == "1"
        ):
            continue
        if f(x["best_alias"]) != 1.0:
            continue
        out.append(r)
    return out


def main(their_dir: Path) -> None:
    write_reference(their_dir)
    examined = tics(their_dir / "gaia_tess_summary.csv")
    final = tics(their_dir / "gaia_tess_final.csv") | tics(their_dir / "ctoi_candidates.csv")
    rows = list(csv.DictReader(OURS.open()))
    seen = [r for r in rows if r["status"] == "seen by TESS"]
    ours_tics = {int(float(r["tic"])) for r in rows if r.get("tic")}
    print(
        f"our statuses: { {s: sum(r['status'] == s for r in rows) for s in sorted({r['status'] for r in rows})} }"
    )
    print(
        f"seen by TESS: {len(seen)} (alias ×1: {sum(f(r['alias']) == 1 for r in seen)}); "
        f"them: {len(examined)} examined, {len(final)} in their final list, 7 kept"
    )
    print(
        f"their 7 kept in our 362: {len(THEIR_KEPT & ours_tics)}; seen by TESS in ours: "
        f"{sorted(THEIR_KEPT & {int(float(r['tic'])) for r in seen})}"
    )
    for t in sorted(THEIR_KEPT - {int(float(r["tic"])) for r in seen}):
        r = next((r for r in rows if r.get("tic") and int(float(r["tic"])) == t), None)
        print(
            f"  their {t}: in ours {r['status'] if r else 'not in the 362'}"
            + (
                f" (SNR {f(r.get('tess_snr')):.1f}, expected {f(r.get('snr_expected')):.0f})"
                if r
                else ""
            )
        )
    print("\nseen by TESS in ours, not kept by them:")
    for r in sorted(seen, key=lambda r: -f(r["tess_snr"])):
        t = int(float(r["tic"]))
        if t in THEIR_KEPT:
            continue
        where = (
            ("rejected: " + THEIR_DROPPED[t])
            if t in THEIR_DROPPED
            else (
                "in their final list"
                if t in final
                else ("examined, dismissed" if t in examined else "NOT EXAMINED")
            )
        )
        flags = []
        if f(r["alias"]) == 2.0:
            flags.append("period ×2 (probable binary)")
        if f(r["tess_depth_ppm"]) > 30000:
            flags.append("deep > 3 %")
        if r.get("odd_even") == "fail":
            flags.append("odd/even")
        if r.get("secondary") == "yes":
            flags.append("secondary eclipse")
        print(
            f"  TIC {t:>10} G={f(r['g_mag']):4.1f} P={f(r['tess_period']):8.4f} (×{r['alias']}) "
            f"SNR={f(r['tess_snr']):5.1f} depth={f(r['tess_depth_ppm']):6.0f} ppm (Gaia {f(r['gaia_depth_ppm']):5.0f}) "
            f"| {where} | {', '.join(flags) or 'no binary hint'}"
        )


if __name__ == "__main__":
    if len(sys.argv) > 1:
        main(Path(sys.argv[1]))
    sel = selected_for_full_vetting()
    print(f"selected for full vetting ({len(sel)}): {sorted(int(float(r['tic'])) for r in sel)}")
