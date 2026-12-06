"""Check 1: the 5-parameter model on the per-epoch measurements recovers the DR4 catalogue."""

from __future__ import annotations

import io
import sys
from concurrent.futures import ThreadPoolExecutor
from typing import Any

import numpy as np
from astropy.io.votable import parse
from common import CTX, adql

from exohunter.ingest import gaia
from exohunter.vet_gaia import epochs as gep
from exohunter.vet_gaia import orbit

IDS = [
    2962397858462848,
    61607255708760960,
    87821330900896256,
    111322601672419712,
    113814537400016768,
    115780949525272192,
    117190351631297152,
    121814107263628416,
    128623485853170432,
    131624808999798656,
]


def astrometry(sid: int) -> gep.AstroEpochs:
    """Per-epoch measurements of one source; checks that the file received is the one for `sid`."""
    s = CTX.settings
    table, cached = gaia.fetch_datalink_product(CTX.cache, s, "EPOCH_ASTROMETRY", int(sid))
    vot = parse(io.BytesIO(cached.read_bytes())).get_first_table()
    got = {int(p.value) for p in vot.params if p.name == "source_id"}
    if got != {int(sid)}:
        raise ValueError(f"DataLink file for {got}, requested {sid}")
    return gep.astrometry_epochs(table, s, s.require_float("gaia.time_zero_point_jd"))


def main(ids: list[int]) -> None:
    cat = adql(
        "SELECT source_id, ref_epoch, phot_g_mean_mag, ruwe, parallax, parallax_error, pmra, "
        "pmra_error, pmdec, pmdec_error FROM gaiadr4.gaia_source WHERE source_id IN ("
        + ", ".join(map(str, ids))
        + ")",
        "study_check1_catalogue",
    )
    with ThreadPoolExecutor(3) as ex:
        eps = dict(zip(ids, ex.map(astrometry, ids), strict=True))
    print(
        "| source_id | G | RUWE | N | reduced χ² | fitted ϖ | ϖ DR4 | offset/σ | μα* offset/σ | μδ offset/σ |"
    )
    print("|---|---|---|---|---|---|---|---|---|---|")
    for r in cat:
        sid = int(r["source_id"])
        ep = eps[sid]
        ref = orbit.year_to_jd(float(r["ref_epoch"]))
        a = orbit.design_5p(ep, ref)
        keep = orbit.robust_mask(a, ep.w, ep.w_err, 5.0)
        f = orbit.wls(a[keep], ep.w[keep], ep.w_err[keep])
        scale = np.sqrt(max(f.chi2 / f.dof, 1.0))
        err = np.sqrt(np.diag(f.cov)) * scale

        def z(i: int, col: str, f: orbit.Fit = f, r: object = r, err: np.ndarray = err) -> float:
            row: Any = r
            return (f.coef[i] - float(row[col])) / np.hypot(err[i], float(row[col + "_error"]))

        print(
            f"| {sid} | {float(r['phot_g_mean_mag']):.2f} | {float(r['ruwe']):.2f} | {keep.sum()}/{len(keep)} | "
            f"{f.chi2 / f.dof:.2f} | {f.coef[2]:.4f} ± {err[2]:.4f} | {float(r['parallax']):.4f} | "
            f"{z(2, 'parallax'):+.1f} | {z(3, 'pmra'):+.1f} | {z(4, 'pmdec'):+.1f} |"
        )


if __name__ == "__main__":
    main([int(x) for x in sys.argv[1:]] or IDS)
