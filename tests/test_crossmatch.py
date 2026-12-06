from __future__ import annotations

import pytest

from exohunter.registry.crossmatch import (
    TicRow,
    match_by_id,
    match_by_position,
    overall_flag,
    propagate,
    separation_arcsec,
)
from exohunter.registry.models import Star

EP = dict(gaia_epoch=2017.5, tic_epoch=2000.0)


def star(pmra: float = 0.0, pmdec: float = 0.0, g: float = 12.0) -> Star:
    return Star("ST-000001", 1, 150.0, 20.0, pmra, pmdec, 5.0, g)


def tic(
    tic_id: int,
    dra_arcsec: float = 0.0,
    ddec_arcsec: float = 0.0,
    g: float = 12.0,
    disp: str | None = None,
) -> TicRow:
    import math

    return TicRow(
        tic_id,
        150.0 + dra_arcsec / 3600.0 / math.cos(math.radians(20.0)),
        20.0 + ddec_arcsec / 3600.0,
        g,
        None,
        disp,
    )


def test_propagate_moves_backwards_in_time() -> None:
    ra, dec = propagate(150.0, 20.0, 0.0, 1000.0, 2017.5, 2000.0)  # 1″/yr toward the north
    assert ra == pytest.approx(150.0)
    assert (dec - 20.0) * 3600 == pytest.approx(-17.5)


def test_propagate_without_pm() -> None:
    assert propagate(1.0, 2.0, None, None, 2017.5, 2000.0) == (1.0, 2.0)


def test_separation() -> None:
    assert separation_arcsec(0.0, 0.0, 0.0, 1.0 / 3600) == pytest.approx(1.0)


def test_unique_match() -> None:
    m = match_by_position(star(), [tic(10, 0.5), tic(11, 30.0)], 3.0, 1.0, **EP)
    assert [x.tic_id for x in m] == [10]
    assert overall_flag(m) == "unique"
    assert m[0].sep_arcsec == pytest.approx(0.5, abs=1e-3)


def test_high_proper_motion_requires_propagation() -> None:
    # Star moving 1″/yr toward the north: at J2000 it was 17.5″ further south.
    s = star(pmdec=1000.0)
    m = match_by_position(s, [tic(10, 0.0, -17.5)], 3.0, 1.0, **EP)
    assert overall_flag(m) == "unique"


def test_ambiguous_keeps_all_ranked() -> None:
    m = match_by_position(star(), [tic(12, 2.0), tic(10, 0.4)], 3.0, 1.0, **EP)
    assert overall_flag(m) == "ambiguous"
    assert [(x.tic_id, x.rank) for x in m] == [(10, 1), (12, 2)]


def test_magnitude_filter_and_artifacts() -> None:
    rows = [tic(10, 0.4, g=15.0), tic(11, 0.5, disp="ARTIFACT")]
    m = match_by_position(star(g=12.0), rows, 3.0, 1.0, **EP)
    assert overall_flag(m) == "missing"
    assert m[0].tic_id is None


def test_match_by_id() -> None:
    assert overall_flag(match_by_id(star(), [tic(10)], **EP)) == "unique"
    assert overall_flag(match_by_id(star(), [tic(10), tic(11)], **EP)) == "ambiguous"
    assert overall_flag(match_by_id(star(), [], **EP)) == "missing"
