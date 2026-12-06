"""Calcul en parallèle : ordre des résultats et erreurs de données remontées."""

from __future__ import annotations

from exohunter.pipeline import Failure, compute_map


def test_compute_map_in_worker_processes() -> None:
    jobs = [("4",), ("x",), ("9",)]
    out = dict(compute_map(float, jobs, workers=2))
    assert out[0] == 4.0 and out[2] == 9.0
    assert isinstance(out[1], Failure) and out[1].kind == "ValueError"


def test_compute_map_sequential_matches() -> None:
    jobs = [("4",), ("x",)]
    out = dict(compute_map(float, jobs, workers=1))
    assert out[0] == 4.0 and isinstance(out[1], Failure)
