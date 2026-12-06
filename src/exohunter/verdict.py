"""Statut final d'un candidat (règle `verdict` de thresholds.yaml, versionnée)."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass

from exohunter.vetting import Thresholds

STATUSES = ("candidat_robuste", "a_suivre", "faux_positif_probable", "non_detecte_tess")


@dataclass(frozen=True)
class Decision:
    status: str
    justifying: list[str]  # identifiants de métriques


def decide(
    verdicts: Mapping[str, tuple[str, str]],
    score: tuple[float, float, float] | None,
    th: Thresholds,
) -> Decision:
    """`verdicts` : test → (verdict, metric_id de la métrique « verdict ») ; `score` : (p, bas, haut)."""
    critical = list(th.raw("critical_tests"))
    fails = [mid for test, (v, mid) in verdicts.items() if test in critical and v == "fail"]
    if fails:
        return Decision("faux_positif_probable", fails)
    detect = verdicts.get("guided_search")
    mono = verdicts.get("monotransit")
    if detect and detect[0] == "fail" and (mono is None or mono[0] != "pass"):
        return Decision("non_detecte_tess", [detect[1]] + ([mono[1]] if mono else []))
    if score is None:
        # Sans probabilité calibrée, aucun candidat n'est déclaré robuste.
        return Decision("a_suivre", [])
    _, lo, hi = score
    if lo >= th.f("robust_p_lo_min"):
        passed = [mid for test, (v, mid) in verdicts.items() if test in critical and v == "pass"]
        return Decision("candidat_robuste", passed)
    if hi <= th.f("fp_p_hi_max"):
        return Decision("faux_positif_probable", [])
    return Decision("a_suivre", [])
