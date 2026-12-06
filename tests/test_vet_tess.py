from __future__ import annotations

from types import SimpleNamespace

import numpy as np
import pandas as pd
import pytest

from exohunter.detect import lightcurve as lcmod
from exohunter.vet_tess import centroid, leo, photometric, triceratops_dr4
from tests.synth import T_START, lightcurve, pixelfile, thresholds

P, T0, DUR = 3.0, T_START + 1.0, 0.12


def _flat(**kw: object):  # type: ignore[no-untyped-def]
    lc = lightcurve(trend=False, **kw)  # type: ignore[arg-type]
    return lc.time, lc.flux


def test_odd_even() -> None:
    th = thresholds("vet_tess")
    t, f = _flat()
    assert photometric.odd_even(t, f, P, T0, DUR, th).verdict == "pass"
    t, f = _flat(odd_depth=0.008)
    res = photometric.odd_even(t, f, P, T0, DUR, th)
    assert res.verdict == "fail"
    assert {v.name for v in res.values} >= {"depth_odd", "depth_even", "sigma", "n_sectors"}


def test_odd_even_ignores_depth_changes_between_sectors() -> None:
    """Cas TOI-5330 : profondeur différente d'un secteur à l'autre, pas entre pairs et impairs."""
    th = thresholds("vet_tess")
    rng = np.random.default_rng(5)

    def sector(epochs: list[int], depth: float) -> tuple[np.ndarray, np.ndarray]:
        t = np.concatenate([T0 + e * P + np.arange(-0.3, 0.3, 2 / 1440) for e in epochs])
        f = 1 - depth * (np.abs(t - T0 - np.round((t - T0) / P) * P) < DUR / 2)
        return t, f + rng.normal(0, 3e-4, len(t))

    # Secteur 1 (profondeur 0,8 %) : surtout des impairs ; secteur 2 (1,2 %) : surtout des pairs.
    t1, f1 = sector([1, 3, 5, 7, 9, 2], 0.008)
    t2, f2 = sector([40, 42, 44, 46, 48, 41], 0.012)
    t, f = np.concatenate([t1, t2]), np.concatenate([f1, f2])
    sec = np.concatenate([np.full(len(t1), 1), np.full(len(t2), 2)])
    assert photometric.odd_even(t, f, P, T0, DUR, th).verdict == "fail"  # artefact
    within = photometric.odd_even(t, f, P, T0, DUR, th, sec)
    assert within.verdict == "pass", within.values
    assert next(v.value for v in within.values if v.name == "n_sectors") == 2
    # Une vraie binaire (impairs plus profonds dans chaque secteur) reste détectée.
    t3, f3 = sector([1, 3, 5, 7, 9, 2, 4, 6, 8], 0.0)
    ep = np.round((t3 - T0) / P).astype(int)
    f3 -= np.where(ep % 2 == 1, 0.012, 0.006) * (np.abs(t3 - T0 - ep * P) < DUR / 2)
    eb = photometric.odd_even(t3, f3, P, T0, DUR, th, np.ones(len(t3), dtype=np.int64))
    assert eb.verdict == "fail"


def test_secondary_eclipse() -> None:
    th = thresholds("vet_tess")
    t, f = _flat()
    assert photometric.secondary_eclipse(t, f, P, T0, DUR, th).verdict == "pass"
    t, f = _flat(secondary=0.002)
    assert photometric.secondary_eclipse(t, f, P, T0, DUR, th).verdict == "fail"


def test_secondary_eclipse_at_any_phase() -> None:
    """Orbite excentrique : éclipse secondaire à la phase 0,73 (cas réel TOI-1635.01 : 0,75),
    invisible pour le test à la phase 0,5, vue par la recherche à toutes les phases."""
    th = thresholds("vet_tess")
    t, f = _flat()
    sec = lcmod.in_transit(t, P, T0 + 0.73 * P, 0.6 * DUR)
    f2 = f.copy()
    f2[sec] -= 0.003
    res = photometric.secondary_eclipse(t, f2, P, T0, DUR, th)
    vals = {v.name: v.value for v in res.values}
    assert res.verdict == "fail"
    assert vals["sigma"] < th.f("secondary_max_sigma")  # rien à la phase 0,5
    assert vals["scan_phase"] == pytest.approx(0.73, abs=0.01)
    assert vals["scan_depth"] == pytest.approx(0.003, rel=0.3)
    assert photometric.secondary_eclipse(t, f, P, T0, DUR, th).verdict == "pass"


def test_secondary_scan_ignores_single_dip() -> None:
    """Un creux isolé (une seule orbite : transit d'une autre planète, défaut) n'est pas une
    éclipse secondaire : la médiane par orbite l'écarte."""
    th = thresholds("vet_tess")
    t, f = _flat()
    one = np.abs(t - (T0 + 4 * P + 0.4 * P)) < DUR / 2
    f2 = f.copy()
    f2[one] -= 0.01
    s = photometric.secondary_scan(t, f2, P, T0, DUR)
    assert s is not None and s.sigma < th.f("secondary_scan_max_sigma")
    assert photometric.secondary_eclipse(t, f2, P, T0, DUR, th).verdict == "pass"


def test_v_shape() -> None:
    th = thresholds("vet_tess")
    t, f = _flat(noise=0.0003)
    assert photometric.v_shape(t, f, P, T0, DUR, th).verdict == "pass"
    v = photometric.trapezoid(lcmod.phase(t, P, T0) * P, 0.004, DUR, 1.0, 0.0)
    res = photometric.v_shape(
        t, v + np.random.default_rng(1).normal(0, 3e-4, len(t)), P, T0, DUR, th
    )
    assert res.verdict == "fail"


def test_centroid_on_target_passes_and_on_neighbour_fails() -> None:
    th = thresholds("vet_tess")
    pf = pixelfile(P, T0, DUR, 0.01)
    res = centroid.centroid_offset([pf], [(150.0, 20.0)], P, T0, DUR, th)
    assert res.verdict == "pass", res.values
    pf = pixelfile(P, T0, DUR, 0.01, source_dx=3)
    res = centroid.centroid_offset([pf], [(150.0, 20.0)], P, T0, DUR, th)
    assert res.verdict == "fail"
    off = next(v for v in res.values if v.name == "offset_arcsec")
    assert off.value == pytest.approx(3 * 21.0, rel=0.2)


def test_aperture_pixels_absolute() -> None:
    pf = pixelfile(P, T0, DUR, 0.01)
    pix = centroid.aperture_pixels(pf)
    assert len(pix) == 9 and pix[:, 0].min() == 104 and pix[:, 1].min() == 204


def test_leo_unavailable(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(leo, "available", lambda: False)
    lc = lightcurve()
    prep = lcmod.detrend([lc], 0.5)
    res = leo.run(prep, 1, P, T0, DUR, None)
    assert [r.verdict for r in res] == ["not_applicable", "not_applicable"]


def test_tess_mag_relation() -> None:
    assert triceratops_dr4.tess_mag(10.0, None) is None
    assert triceratops_dr4.tess_mag(10.0, 0.8) == pytest.approx(
        10.0 - 0.00522555 * 0.512 + 0.0891337 * 0.64 - 0.633923 * 0.8 + 0.0324473
    )


class FakeTarget:
    """Imite l'objet `target` de TRICERATOPS (tableau `stars`, `pix_coords`, `add_star`)."""

    def __init__(self, ID: int, sectors: np.ndarray) -> None:
        ra0, dec0 = 150.0, 20.0
        offsets = [(0, 0), (30, 0), (0, 40), (-25, -25)]  # secondes d'arc
        self.stars = pd.DataFrame(
            {
                "ID": [str(ID), "a", "b", "c"],
                "Tmag": [10.0, 12, 13, 14],
                "ra": [ra0 + dx / 3600 / np.cos(np.radians(dec0)) for dx, _ in offsets],
                "dec": [dec0 + dy / 3600 for _, dy in offsets],
            }
        )
        # 1 pixel = 21″, colonne = −RA (est à gauche), ligne = +Dec.
        self.pix_coords = [np.array([[50 - dx / 21, 60 + dy / 21] for dx, dy in offsets])]
        self.calls: list[str] = []
        self.FPP, self.NFPP = 0.004, 0.0001

    def add_star(self, ID: str, Tmag: float, bound: bool) -> None:
        self.stars = pd.concat(
            [self.stars, pd.DataFrame([[ID, Tmag]], columns=["ID", "Tmag"])]
        ).reset_index(drop=True)
        self.pix_coords = [np.vstack([p, p[0]]) for p in self.pix_coords]

    def calc_depths(self, tdepth: float, all_ap_pixels: list[np.ndarray]) -> None:
        self.calls.append("depths")

    def calc_probs(self, **kw: object) -> None:
        self.calls.append("probs")
        self.probs_kw = kw


def test_triceratops_wrapper_places_dr4_neighbour() -> None:
    th = thresholds("vet_tess")
    nb_new = triceratops_dr4.Neighbour(
        7, 150.0 + 42 / 3600 / np.cos(np.radians(20.0)), 20.0, 0.0, 0.0, 15.0, 1.0
    )
    nb_known = triceratops_dr4.Neighbour(
        8, 150.0 + 30 / 3600 / np.cos(np.radians(20.0)), 20.0, 0.0, 0.0, 12.3, 0.9
    )
    holder: dict[str, FakeTarget] = {}

    def factory(ID: int, sectors: np.ndarray) -> FakeTarget:
        holder["t"] = FakeTarget(ID, sectors)
        return holder["t"]

    res = triceratops_dr4.run(
        42,
        [1],
        [np.array([[50, 60]])],
        np.zeros(5),
        np.ones(5),
        1e-3,
        3.0,
        0.004,
        [nb_new, nb_known],
        2017.5,
        2000.0,
        th,
        factory=factory,
        exptime_d=30.0 / 1440.0,
    )
    assert res.verdict == "pass"
    tgt = holder["t"]
    assert tgt.calls == ["depths", "probs"]
    # Pose des FFI (30 min) transmise : sinon TRICERATOPS suppose 2 min.
    assert tgt.probs_kw["exptime"] == pytest.approx(30.0 / 1440.0)
    assert tgt.probs_kw["parallel"] is True and tgt.probs_kw["nsamples"] == 20
    assert len(tgt.stars) == 5 and tgt.stars["ID"].iloc[-1] == "DR4-7"
    # 42″ à l'est → 2 pixels vers les colonnes décroissantes.
    assert tgt.pix_coords[0][-1] == pytest.approx([48.0, 60.0], abs=1e-6)


def test_triceratops_failure_is_inconclusive() -> None:
    def broken(**kw: object) -> SimpleNamespace:
        raise RuntimeError("TIC indisponible")

    res = triceratops_dr4.run(
        1,
        [1],
        [],
        np.zeros(1),
        np.ones(1),
        1e-3,
        3.0,
        0.004,
        [],
        2017.5,
        2000.0,
        thresholds("vet_tess"),
        factory=broken,
    )
    assert res.verdict == "inconclusive" and "TIC indisponible" in res.notes


def test_centroid_shift_toward_brighter_neighbour_is_inconclusive() -> None:
    """Cas réel TOI-5330 : décalage de 13″ vers le sud-ouest, voisine G = 9,6 (ΔG = −3,25) à 45″."""
    th = thresholds("vet_tess")
    off = np.array([-9.0, -9.3])
    sw = (-31.1, -32.9, -3.25)
    assert centroid.toward_bright(off, [sw], th) == sw
    assert centroid.toward_bright(off, [(-4.0, 8.6, 5.58)], th) is None  # faible et au nord-ouest
    assert centroid.toward_bright(off, [(31.1, 32.9, -3.25)], th) is None  # direction opposée
    pf = pixelfile(P, T0, DUR, 0.01, source_dx=3)
    plain = centroid.centroid_offset([pf], [(150.0, 20.0)], P, T0, DUR, th)
    east = next(v.value for v in plain.values if v.name == "offset_east")
    north = next(v.value for v in plain.values if v.name == "offset_north")
    flagged = centroid.centroid_offset(
        [pf], [(150.0, 20.0)], P, T0, DUR, th, [(2 * east, 2 * north, -1.0)]
    )
    assert plain.verdict == "fail" and flagged.verdict == "inconclusive"
    assert "voisine plus brillante" in flagged.notes


def _neighbour_offset(pf: object) -> tuple[float, float, float]:
    """Voisine de l'imagette simulée (pixel 8, 5), en (est, nord) secondes d'arc, ΔG ≈ +1."""
    from astropy.coordinates import SkyCoord

    w = pf.wcs.pixel_to_world(8, 5)  # type: ignore[attr-defined]
    dra, ddec = SkyCoord(150.0, 20.0, unit="deg").spherical_offsets_to(w)
    return float(dra.to_value("arcsec")), float(ddec.to_value("arcsec")), 1.0


def test_psf_source_test_finds_the_varying_star() -> None:
    th = thresholds("vet_tess")
    pf = pixelfile(P, T0, DUR, 0.01)
    nb = _neighbour_offset(pf)
    on_target = centroid.source_test([pf], [(150.0, 20.0)], P, T0, DUR, 0.01, th, [nb])
    assert on_target.verdict == "pass", on_target.values
    pf = pixelfile(P, T0, DUR, 0.01, source_dx=3)
    on_neighbour = centroid.source_test([pf], [(150.0, 20.0)], P, T0, DUR, 0.01, th, [nb])
    values = {v.name: v.value for v in on_neighbour.values}
    assert on_neighbour.verdict == "fail" and values["best_is_target"] == 0.0
    assert "voisine" in on_neighbour.notes


def test_psf_source_test_without_signal_is_inconclusive() -> None:
    th = thresholds("vet_tess")
    pf = pixelfile(P, T0, DUR, 0.0)
    res = centroid.source_test([pf], [(150.0, 20.0)], P, T0, DUR, 0.01, th, [_neighbour_offset(pf)])
    assert res.verdict == "inconclusive"
    assert centroid.source_test([], [], P, T0, DUR, 0.01, th).verdict == "not_applicable"


def test_triceratops_scenario_breakdown_sums_over_stars() -> None:
    probs = pd.DataFrame(
        {
            "ID": [42, 42, 7, 8],
            "scenario": ["TP", "EB", "NEB", "NEB"],
            "prob": [0.9, 0.06, 0.03, 0.01],
        }
    )
    out = triceratops_dr4.scenario_probs(probs)
    assert out == pytest.approx({"TP": 0.9, "EB": 0.06, "NEB": 0.04})
    assert triceratops_dr4.scenario_probs(None) == {}
