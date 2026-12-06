"""Summary of repeated TRICERATOPS runs for one candidate (FPP, NFPP, scenarios).

TRICERATOPS draws its simulated systems at random: FPP and NFPP vary from one run to the next.
We run `vet-tess --triceratops` several times (each run is kept in the `metrics` table), then
this script gathers the runs that have the per-scenario breakdown (code after the exposure-time
fix) and gives the mean and standard deviation.

Usage: python triceratops_repeat_summary.py EH-000387
Output: reports/triceratops_<cand>.csv (one row per run).
"""

from __future__ import annotations

import csv
import statistics
import sys
from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parents[2]
DB = ROOT / "data/results/exohunter.duckdb"


def main(cand: str) -> None:
    con = duckdb.connect(str(DB), read_only=True)
    rows = con.execute(
        "SELECT run_id, code_version, name, value FROM metrics "
        "WHERE cand_id = ? AND module = 'vet_tess' AND test = 'triceratops' AND value IS NOT NULL",
        [cand],
    ).fetchall()
    runs: dict[str, dict[str, object]] = {}
    for run_id, version, name, value in rows:
        runs.setdefault(run_id, {"run_id": run_id, "code_version": version})[name] = value
    # Only runs with the per-scenario breakdown (and the right exposure time).
    kept = [r for r in runs.values() if any(str(k).startswith("prob_") for k in r)]
    kept.sort(key=lambda r: str(r["run_id"]))
    if not kept:
        sys.exit(f"no TRICERATOPS run with scenarios for {cand}")
    keys: list[str] = []
    for r in kept:
        keys += [k for k in r if k not in keys]
    out = ROOT / f"reports/triceratops_{cand}.csv"
    with out.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        w.writerows(kept)
    print(f"{len(kept)} run(s) → {out.relative_to(ROOT)}")
    for k in ["FPP", "NFPP", *sorted(k for k in keys if k.startswith("prob_"))]:
        vals = [float(r[k]) for r in kept if k in r]  # type: ignore[arg-type]
        sd = statistics.stdev(vals) if len(vals) > 1 else float("nan")
        print(
            f"  {k:14s} mean {statistics.mean(vals):.4f}  std {sd:.4f}  "
            f"min {min(vals):.4f}  max {max(vals):.4f}"
        )


if __name__ == "__main__":
    main(sys.argv[1])
