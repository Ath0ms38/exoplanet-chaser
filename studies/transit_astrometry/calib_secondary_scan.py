"""Calibration de la recherche d'éclipse secondaire à toutes les phases, sur de vraies courbes TESS
en cache, dans les conditions d'emploi : éphéméride réelle d'un TOI d'ExoFOP, transits de tous les
TOI de l'étoile masqués. Planètes confirmées ou connues (CP, KP) : un creux signalé est une fausse
alarme (sauf occultation réelle d'un Jupiter chaud, peu profonde). Faux positifs (FP) : beaucoup
sont des binaires à éclipses, que le test doit signaler."""

from __future__ import annotations

import math
import os
import re
import sys

import numpy as np
from astropy.table import Table
from common import CTX

from exohunter.detect.lightcurve import in_transit
from exohunter.pipeline import prepare, tess_data
from exohunter.vet_tess.photometric import secondary_scan
from exohunter.vetting import Thresholds

TOI_CSV = CTX.root / "data/raw/exofop/toi/2026-12-06.csv"


def num(x: object) -> float:
    try:
        return float(x)  # type: ignore[arg-type]
    except (TypeError, ValueError):
        return math.nan


def main(limit: int) -> None:
    os.environ["EXOHUNTER_OFFLINE"] = "1"
    cached = {
        int(m.group(1))
        for p in (CTX.root / "data/raw/mast/tess_files").glob("*lc.fits*")
        if not p.name.endswith(".json") and (m := re.search(r"-0*(\d+)-\d{4}-[a-z]_lc", p.name))
    }
    tois: dict[int, list[dict[str, float | str]]] = {}
    for r in Table.read(TOI_CSV, format="csv"):
        tic = int(r["TIC ID"])
        if tic in cached:
            tois.setdefault(tic, []).append(
                {
                    "toi": str(r["TOI"]),
                    "disp": str(r["TFOPWG Disposition"]).strip(),
                    "P": num(r["Period (days)"]),
                    "t0": num(r["Epoch (BJD)"]),
                    "dur": num(r["Duration (hours)"]) / 24,
                    "depth": num(r["Depth (ppm)"]) * 1e-6,
                }
            )
    thd = Thresholds(CTX.thresholds, "detect")
    res: dict[str, list[tuple[str, float, float]]] = {"CP/KP": [], "FP": []}
    n = 0
    for tic, rows in sorted(tois.items()):
        good = [
            r
            for r in rows
            if float(r["P"]) > 0 and float(r["dur"]) > 0 and math.isfinite(float(r["t0"]))
        ]
        tests = [r for r in good if r["disp"] in ("CP", "KP", "FP")]
        if not tests or n >= limit:
            continue
        try:
            lcs, _ = tess_data(CTX, tic, with_tpf=False)
        except Exception:
            continue
        if not lcs:
            continue
        n += 1
        p = prepare(lcs, None, thd)
        mask = np.zeros(len(p.time), dtype=bool)
        for r in good:
            mask |= in_transit(p.time, float(r["P"]), float(r["t0"]), 2 * float(r["dur"]))
        for r in tests:
            # les autres TOI de l'étoile sont masqués ; le sien l'est dans secondary_scan
            others = mask & ~in_transit(p.time, float(r["P"]), float(r["t0"]), 2 * float(r["dur"]))
            s = secondary_scan(
                p.time[~others], p.flux[~others], float(r["P"]), float(r["t0"]), float(r["dur"])
            )
            if s is not None:
                key = "FP" if r["disp"] == "FP" else "CP/KP"
                res[key].append(
                    (
                        str(r["toi"]),
                        s.sigma,
                        s.depth / float(r["depth"]) if r["depth"] else math.nan,
                    )
                )
    print(f"étoiles : {n}")
    for key, v in res.items():
        sig = np.array([x[1] for x in v])
        print(f"\n{key} : {len(v)} TOI")
        for thr in (5, 7, 10, 15, 20):
            print(f"  σ > {thr:>2} : {np.mean(sig > thr):.1%}")
        for toi, sg, ratio in sorted(v, key=lambda x: -x[1])[:8]:
            print(f"    TOI-{toi} σ = {sg:.1f}, profondeur secondaire / primaire = {ratio:.3f}")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 300)
