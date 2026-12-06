"""Extrait de vraies courbes TESS (cache data/raw) vers de petits fichiers de test.

Usage (depuis la racine du dépôt, cache rempli) :
    EXOHUNTER_OFFLINE=1 uv run python tests/fixtures/real/extract.py

Chaque courbe est détendancée par le pipeline, puis moyennée par tranches de 10 minutes
pour rester légère. Les empreintes SHA-256 des fichiers MAST d'origine sont écrites dans
`provenance.json`.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from exohunter.ingest.cache import Cache
from exohunter.ingest.tess import TessClient, best_per_sector, read_lightcurve

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
BIN_D = 10.0 / 1440.0

TARGETS = {
    # nom : (TIC, secteurs à garder ou None pour tous)
    "hatp25": (35022727, [70, 71]),
    "toi5330": (436843539, None),
    "rotator_eh3": (238329483, [None]),
}


def binned(t: np.ndarray, f: np.ndarray, e: np.ndarray) -> tuple[np.ndarray, ...]:
    idx = np.floor((t - t[0]) / BIN_D).astype(np.int64)
    _, inv, n = np.unique(idx, return_inverse=True, return_counts=True)
    tb = np.bincount(inv, t) / n
    fb = np.bincount(inv, f) / n
    eb = np.sqrt(np.bincount(inv, e**2)) / n
    return tb, fb, eb


def main() -> None:
    client = TessClient(Cache(ROOT / "data/raw"))
    provenance: dict[str, list[dict[str, object]]] = {}
    for name, (tic, keep) in TARGETS.items():
        prods, _ = client.products(tic)
        lcs = best_per_sector(prods, "lc")
        if keep == [None]:
            lcs = lcs[:1]
        elif keep is not None:
            lcs = [p for p in lcs if p.sector in keep]
        arrays: dict[str, list[np.ndarray]] = {"time": [], "flux": [], "flux_err": [], "sector": []}
        provenance[name] = []
        for p in lcs:
            cached = client.download(p)
            lc = read_lightcurve(cached, p.author, p.sector)
            tb, fb, eb = binned(lc.time, lc.flux, lc.flux_err)
            arrays["time"].append(tb)
            arrays["flux"].append(fb.astype(np.float32))
            arrays["flux_err"].append(eb.astype(np.float32))
            arrays["sector"].append(np.full(len(tb), p.sector, dtype=np.int16))
            provenance[name].append(
                {
                    "tic": tic,
                    "sector": p.sector,
                    "author": p.author,
                    "file": p.filename,
                    "sha256": cached.sha256,
                }
            )
        np.savez_compressed(
            OUT / f"{name}_tess.npz", **{k: np.concatenate(v) for k, v in arrays.items()}
        )
    (OUT / "provenance.json").write_text(json.dumps(provenance, indent=2) + "\n")


if __name__ == "__main__":
    main()
