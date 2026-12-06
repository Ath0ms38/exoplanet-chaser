"""Compare our quick check of the 362 with the public work of shikharsehgal1
(github.com/shikharsehgal1/tess-gaia-dr4-candidates, state of 6 December 2026, local copy passed
as argument: a folder containing gaia_tess_summary.csv, gaia_tess_final.csv, ctoi_candidates.csv).

For each candidate that TESS sees at the Gaia period (alias ×1, ×1/2 or ×2): did they examine it?
Did they keep it? Candidates seen by TESS that they did not examine or did not keep are listed,
with binary hints (alias ×2, depth, odd/even, secondary eclipse).
"""

from __future__ import annotations

import csv
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OURS = ROOT / "reports/gaia362_quick_tess_check.csv"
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


def main(their_dir: Path) -> None:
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
    main(Path(sys.argv[1]))
