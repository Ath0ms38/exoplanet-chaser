"""Reverse study 2: did TESS observe the star at the time of a predicted transit?

For the ASOI candidates of rev1 (transit probability ≥ P_MIN): TESS sectors covering the star
(MAST TESScut service, cached), sector dates (tess_sectors.json, taken from the TSTART/TSTOP
headers of the cached light curves), then the probability that a predicted conjunction time falls
inside an observed sector: normal law of the time, uncertainty propagated cycle by cycle
(t_periastron, period, ω); ω known to 180° → two possible times, weight ½ each.

Expected yield: Σ P(transit) × P(observed). Output: reports/reverse_tess_coverage.csv.
"""

from __future__ import annotations

import csv
import json
import math
import sys
import time
from pathlib import Path

import httpx
from common import CTX
from scipy.stats import norm

from exohunter.ingest.tap import USER_AGENT

IN = CTX.root / "reports/reverse_transit_probabilities.csv"
OUT = CTX.root / "reports/reverse_tess_coverage.csv"
SECTORS = json.loads((Path(__file__).parent / "tess_sectors.json").read_text())
URL = "https://mast.stsci.edu/tesscut/api/v0.1/sector"


def sectors_for(ra: float, dec: float) -> list[int]:
    key = f"{ra:.5f}_{dec:+.5f}"

    def fetch() -> bytes:
        time.sleep(1.0)  # politeness towards MAST
        r = httpx.get(
            URL,
            params={"ra": f"{ra:.6f}", "dec": f"{dec:.6f}", "radius": "0m"},
            headers={"User-Agent": USER_AGENT},
            timeout=60,
        )
        r.raise_for_status()
        return r.content

    cached = CTX.cache.get_or_fetch("mast", "tesscut_sector", key, "json", fetch, {"url": URL})
    res = json.loads(cached.read_bytes())["results"]
    return sorted({int(x["sector"]) for x in res})


def p_observed(r: dict[str, str], secs: list[int]) -> tuple[float, int]:
    per = float(r["period"])
    s_tp, s_p, s_w = float(r["sigma_tp_d"]), float(r["sigma_p_d"]), float(r["sigma_w_d"])
    tp = float(r["t_peri_bjd"])
    total, n_windows = 0.0, 0
    for key in ("t_conj_bjd", "t_conj_alt_bjd"):
        tc = float(r[key])
        p = 0.0
        for s in secs:
            if str(s) not in SECTORS:
                continue
            a, b = SECTORS[str(s)]
            for k in range(math.floor((a - tc) / per) - 1, math.ceil((b - tc) / per) + 2):
                t_k = tc + k * per
                sig = math.sqrt(s_tp**2 + ((t_k - tp) / per * s_p) ** 2 + s_w**2)
                sig = max(sig, 0.01)
                pk = float(norm.cdf((b - t_k) / sig) - norm.cdf((a - t_k) / sig))
                if pk > 1e-4:
                    n_windows += 1
                p += pk
        total += 0.5 * min(p, 1.0)
    return total, n_windows


def main(p_min: float) -> None:
    rows = [r for r in csv.DictReader(IN.open()) if float(r["p_transit"]) >= p_min]
    print(f"candidates with P(transit) ≥ {p_min}: {len(rows)}", flush=True)
    out = []
    for k, r in enumerate(rows, 1):
        try:
            secs = sectors_for(float(r["ra"]), float(r["dec"]))
        except Exception as exc:
            print(f"  {r['candidate']}: {type(exc).__name__}", flush=True)
            continue
        p_obs, _n_win = p_observed(r, secs)
        out.append(
            r
            | {
                "n_sectors": len(secs),
                "p_observed": p_obs,
                "p_yield": float(r["p_transit"]) * p_obs,
            }
        )
        if k % 100 == 0:
            print(f"  {k}/{len(rows)}", flush=True)
    with OUT.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(out)
    y = sum(float(o["p_yield"]) for o in out)
    print(f"\nwritten: {OUT.relative_to(CTX.root)}")
    print(f"transits expected in the TESS data (Σ P(transit) × P(observed)): {y:.1f}")
    for lab, lo, hi in (("planet", 0, 13), ("brown dwarf", 13, 80), ("star", 80, 1e9)):
        sel = [o for o in out if lo <= float(o["m2_mj"]) < hi]
        print(
            f"  {lab:12s} {sum(float(o['p_yield']) for o in sel):5.1f} (out of {len(sel)} candidates)"
        )
    print("\nbest candidates:")
    for o in sorted(out, key=lambda o: -float(o["p_yield"]))[:25]:
        print(
            f"  {o['candidate']} G={float(o['g_mag']):.1f} P={float(o['period']):.0f} d "
            f"i={float(o['inclination']):.1f}±{float(o['inclination_error']):.1f}° "
            f"m2={float(o['m2_mj']):.0f} MJ depth={float(o['depth']) * 100:.1f} % "
            f"duration={float(o['duration_h']):.0f} h σ_tc={float(o['sigma_tc_2021_d']):.1f} d "
            f"sectors={o['n_sectors']} P_tr={float(o['p_transit']):.2f} P_obs={float(o['p_observed']):.2f} "
            f"→ {float(o['p_yield']):.3f} {o['known_system']} {o['toi']}"
        )


if __name__ == "__main__":
    main(float(sys.argv[1]) if len(sys.argv) > 1 else 0.01)
