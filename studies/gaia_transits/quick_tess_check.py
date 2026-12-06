"""Vérification rapide des 362 nouveaux candidats de transit Gaia DR4 avec les courbes TESS.

Question unique par candidat : TESS voit-il un creux à la période Gaia (ou à un alias simple :
×1/2, ×2) ? Courbes de lumière seulement (pas de fichiers de pixels), détendancées comme dans le
pipeline, regroupées par 10 min, puis BLS sur une fenêtre de ± 0,3 % autour de chaque période
(l'éphéméride Gaia, extrapolée de 2014–2020 aux années TESS, ne fixe pas la phase).

Classement :
- « vu par TESS » : significativité BLS ≥ SNR_SEEN ;
- « absent » : significativité < SNR_ABSENT alors que la profondeur Gaia aurait donné ≥ SNR_EXPECT ;
- sinon « non concluant » (trop peu de données ou signal attendu trop faible).
Pour les creux vus : profondeur TESS / profondeur Gaia, pair/impair, éclipse secondaire à toutes
les phases (seuil calibré du pipeline), présence dans la liste des TOI d'ExoFOP (même TIC).

Ce n'est pas le verdict du pipeline : un tri, pour savoir où regarder d'abord.
Sortie : reports/gaia362_verification_rapide.csv (+ résumé à l'écran).
"""

from __future__ import annotations

import csv
import glob
import math
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from astropy.table import Table
from astropy.timeseries import BoxLeastSquares

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "transit_astrometry"))
from common import CTX, adql

from exohunter.ingest.catalogs import TicClient
from exohunter.pipeline import bin_series, prepare, tess_data
from exohunter.registry.crossmatch import separation_arcsec
from exohunter.timescales import gaia_to_bjd_tdb
from exohunter.vet_tess.photometric import odd_even, secondary_scan
from exohunter.vetting import Thresholds

OUT = CTX.root / "reports/gaia362_verification_rapide.csv"
LIST = glob.glob(str(CTX.root / "data/raw/gaia/campaign_gaia_dr4_new_362/*.vot"))
TOI_CSV = CTX.root / "data/raw/exofop/toi/2026-12-06.csv"
ALIASES = (1.0, 0.5, 2.0)
WINDOW = 0.003  # fenêtre relative autour de chaque période
BIN_D = 10 / 1440
SNR_SEEN, SNR_ABSENT, SNR_EXPECT = 10.0, 7.0, 20.0


def f(x: object) -> float:
    try:
        v = float(x)  # type: ignore[arg-type]
    except (TypeError, ValueError):
        return math.nan
    return v


def positions(ids: list[int]) -> dict[int, dict[str, float]]:
    q = (
        "SELECT source_id, ra, dec, pmra, pmdec, phot_g_mean_mag FROM gaiadr4.gaia_source "
        f"WHERE source_id IN ({', '.join(map(str, ids))})"
    )
    t = adql(q, "study_gaia362_positions")
    return {
        int(r["source_id"]): {k: f(r[k]) for k in ("ra", "dec", "pmra", "pmdec", "phot_g_mean_mag")}
        for r in t
    }


def tic_of(sid: int, p: dict[str, float]) -> tuple[int | None, str]:
    # TIC : positions J2000 ; Gaia DR4 : J2017,5
    dec = p["dec"] - (p["pmdec"] if math.isfinite(p["pmdec"]) else 0) * 17.5 / 3.6e6
    ra = p["ra"] - (p["pmra"] if math.isfinite(p["pmra"]) else 0) * 17.5 / 3.6e6 / math.cos(
        math.radians(dec)
    )
    t, _ = TicClient(CTX.cache).cone(ra, dec, 10.0)
    if len(t) == 0:
        return None, "aucune étoile TIC à 10″"
    gaia = [str(g) for g in t["GAIA"]]
    if str(sid) in gaia:
        return int(t["ID"][gaia.index(str(sid))]), "identifiant Gaia"
    d = np.array(
        [separation_arcsec(ra, dec, f(a), f(b)) for a, b in zip(t["ra"], t["dec"], strict=True)]
    )
    tm = np.array([f(x) for x in t["Tmag"]])
    ok = np.abs(tm - (p["phot_g_mean_mag"] - 0.6)) < 1.5
    idx = np.nonzero(ok & (d < 3))[0]
    if len(idx) == 0:
        return None, "pas de correspondance sûre"
    k = idx[np.argmin(d[idx])]
    return int(t["ID"][k]), f"position ({d[k]:.1f}″)"


def bls_at(t: np.ndarray, fl: np.ndarray, sig: float, per: float, dur: float) -> dict[str, float]:
    span = t.max() - t.min()
    step = 0.25 * per * dur / span
    n = int(min(max(2 * WINDOW * per / step, 50), 6000))
    periods = np.linspace(per * (1 - WINDOW), per * (1 + WINDOW), n)
    durs = [d for d in (dur * 0.6, dur, dur * 1.5) if d < 0.3 * per]
    bls = BoxLeastSquares(t, fl, dy=np.full_like(fl, sig))
    r = bls.power(periods, durs, objective="snr")
    k = int(np.argmax(r.depth_snr))
    return {
        "period": float(r.period[k]),
        "t0": float(r.transit_time[k]),
        "duration": float(r.duration[k]),
        "depth": float(r.depth[k]),
        "snr": float(r.depth_snr[k]),
    }


def check(
    row: Table.Row, pos: dict[int, dict[str, float]], toi: dict[int, str]
) -> dict[str, object]:
    sid = int(row["SOURCE_ID"])
    per, dur = f(row["transit_period"]), f(row["transit_duration"])
    depth_g = 1 - 10 ** (-0.4 * f(row["transit_depth"]) / 1000)
    t0_g = float(
        gaia_to_bjd_tdb(
            f(row["transit_reference_time"]), CTX.settings.require_float("gaia.time_zero_point_jd")
        )
    )
    out: dict[str, object] = {
        "source_id": sid,
        "g_mag": pos.get(sid, {}).get("phot_g_mean_mag", math.nan),
        "gaia_period": per,
        "gaia_depth_ppm": depth_g * 1e6,
        "gaia_duration_h": dur * 24,
        "gaia_t0_bjd": t0_g,
    }
    if sid not in pos:
        out["status"] = "pas de position Gaia"
        return out
    try:
        tic, how = tic_of(sid, pos[sid])
    except Exception as exc:
        out["status"] = f"TIC : erreur ({type(exc).__name__})"
        return out
    out["tic"], out["tic_match"] = tic, how
    out["toi"] = toi.get(tic, "") if tic else ""
    if tic is None:
        out["status"] = "pas de TIC"
        return out
    try:
        lcs, _ = tess_data(CTX, tic, with_tpf=False)
    except Exception as exc:
        out["status"] = f"TESS : erreur ({type(exc).__name__})"
        return out
    out["n_sectors"] = len(lcs)
    if not lcs:
        out["status"] = "pas de courbe TESS"
        return out
    prep = prepare(lcs, None, Thresholds(CTX.thresholds, "detect"))
    t, fl, e = (np.asarray(x, float) for x in (prep.time, prep.flux, prep.flux_err))
    g = np.isfinite(t) & np.isfinite(fl) & np.isfinite(e)
    tb, fb, _ = bin_series(t[g], fl[g], e[g], BIN_D)
    if len(tb) < 300:
        out["status"] = "trop peu de points TESS"
        return out
    sig = 1.4826 * float(np.median(np.abs(fb - np.median(fb))))
    n_in = len(tb) * dur / per
    out["noise_ppm_10min"] = sig * 1e6
    out["snr_expected"] = depth_g / sig * math.sqrt(max(n_in, 0))
    best: dict[str, float] | None = None
    best_alias = 1.0
    for a in ALIASES:
        p = per * a
        if p < 0.3 or p > 0.5 * (tb.max() - tb.min()):
            continue
        r = bls_at(tb, fb, sig, p, max(dur, 1.5 * BIN_D))
        if best is None or r["snr"] > best["snr"]:
            best, best_alias = r, a
    if best is None:
        out["status"] = "période hors de portée de TESS"
        return out
    out |= {
        "alias": best_alias,
        "tess_period": best["period"],
        "tess_t0": best["t0"],
        "tess_depth_ppm": best["depth"] * 1e6,
        "tess_snr": best["snr"],
        "depth_ratio": best["depth"] / depth_g,
    }
    if best["snr"] >= SNR_SEEN and best["depth"] > 0:
        out["status"] = "vu par TESS"
        th = Thresholds(CTX.thresholds, "vet_tess")
        oe = odd_even(t[g], fl[g], best["period"], best["t0"], best["duration"], th, prep.sector[g])
        out["odd_even"] = oe.verdict
        s = secondary_scan(t[g], fl[g], best["period"], best["t0"], best["duration"])
        if s is not None:
            out["secondary_sigma"] = s.sigma
            out["secondary_phase"] = s.phase
            out["secondary_depth_ppm"] = s.depth * 1e6
            out["secondary"] = "oui" if s.sigma > th.f("secondary_scan_max_sigma") else "non"
    elif best["snr"] < SNR_ABSENT and float(out["snr_expected"]) >= SNR_EXPECT:  # type: ignore[arg-type]
        out["status"] = "absent"
    else:
        out["status"] = "non concluant"
    return out


def main() -> None:
    if len(LIST) != 1:
        raise SystemExit(f"liste de la campagne introuvable : {LIST}")
    rows = list(Table.read(LIST[0]))
    pos = positions([int(r["SOURCE_ID"]) for r in rows])
    toi: dict[int, str] = {}
    for r in csv.DictReader(TOI_CSV.open()):
        try:
            toi[int(r["TIC ID"])] = (
                f"TOI-{r['TOI']} {r['TFOPWG Disposition'] or r['TESS Disposition']} P={f(r['Period (days)']):.3f}"
            )
        except ValueError:
            continue
    print(f"candidats : {len(rows)}", flush=True)
    out: list[dict[str, object]] = []
    with ThreadPoolExecutor(8) as ex:
        for k, o in enumerate(ex.map(lambda r: check(r, pos, toi), rows), 1):
            out.append(o)
            if o.get("status") == "vu par TESS":
                print(
                    f"  [{k}] {o['source_id']} TIC {o['tic']} G={float(o['g_mag']):.1f} P_Gaia={float(o['gaia_period']):.4f} "  # type: ignore[arg-type]
                    f"→ TESS P={float(o['tess_period']):.4f} (×{o['alias']}) SNR={float(o['tess_snr']):.0f} "  # type: ignore[arg-type]
                    f"prof. {float(o['tess_depth_ppm']):.0f} ppm (Gaia {float(o['gaia_depth_ppm']):.0f}) "  # type: ignore[arg-type]
                    f"pair/impair {o.get('odd_even')} secondaire {o.get('secondary', '?')} {o.get('toi', '')}",
                    flush=True,
                )
            elif k % 25 == 0:
                print(f"  {k}/{len(rows)}", flush=True)
    keys: list[str] = []
    for o in out:
        keys += [k for k in o if k not in keys]
    with OUT.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        w.writerows(out)
    from collections import Counter

    print(f"\nécrit : {OUT.relative_to(CTX.root)}")
    print(Counter(str(o["status"]) for o in out).most_common())


if __name__ == "__main__":
    main()
