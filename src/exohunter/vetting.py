"""Interface commune des tests (§3.5 de la spécification).

Chaque test est une fonction pure de ses entrées : mêmes données et mêmes seuils
donnent le même résultat. Les seuils viennent de `configs/thresholds.yaml`.
"""

from __future__ import annotations

import hashlib
import json
from collections.abc import Iterable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Literal, Protocol

import numpy as np

from exohunter.config import Config
from exohunter.store import VERDICTS, Metric

Verdict = Literal["pass", "fail", "inconclusive", "not_applicable"]


@dataclass(frozen=True)
class Value:
    """Une grandeur chiffrée produite par un test."""

    name: str
    value: float | None
    unit: str | None = None
    err_lo: float | None = None
    err_hi: float | None = None


@dataclass(frozen=True)
class TestResult:
    test: str
    module: str
    values: list[Value]
    verdict: str  # pass, fail, inconclusive ou not_applicable (vérifié à la création)
    notes: str = ""
    figure_path: Path | None = None
    extra: dict[str, Any] = field(
        default_factory=dict
    )  # données pour les figures (non chiffrées en base)

    __test__ = False  # pas une classe de test pytest

    def __post_init__(self) -> None:
        if self.verdict not in VERDICTS:
            raise ValueError(f"Verdict invalide pour {self.test} : {self.verdict}")

    def to_metrics(
        self, cand_id: str | None, star_id: str | None, inputs_hash: str
    ) -> list[Metric]:
        out = []
        for v in self.values:
            out.append(
                Metric(
                    cand_id=cand_id,
                    star_id=star_id,
                    module=self.module,
                    test=self.test,
                    name=v.name,
                    value=_finite(v.value),
                    verdict=self.verdict,
                    inputs_hash=inputs_hash,
                    unit=v.unit,
                    err_lo=_finite(v.err_lo),
                    err_hi=_finite(v.err_hi),
                    figure_path=str(self.figure_path) if self.figure_path else None,
                    notes=self.notes or None,
                )
            )
        # Le verdict lui-même est une métrique (valeur 1 = pass, 0 = fail, NULL sinon).
        code = {"pass": 1.0, "fail": 0.0}.get(self.verdict)
        out.append(
            Metric(
                cand_id,
                star_id,
                self.module,
                self.test,
                "verdict",
                code,
                self.verdict,
                inputs_hash,
                notes=self.notes or None,
            )
        )
        return out


def _finite(x: float | None) -> float | None:
    if x is None:
        return None
    x = float(x)
    return x if np.isfinite(x) else None


def not_applicable(module: str, test: str, reason: str, **values: float | None) -> TestResult:
    return TestResult(
        test, module, [Value(k, v) for k, v in values.items()], "not_applicable", reason
    )


def inconclusive(module: str, test: str, reason: str, **values: float | None) -> TestResult:
    return TestResult(
        test, module, [Value(k, v) for k, v in values.items()], "inconclusive", reason
    )


class Thresholds:
    """Accès typé aux seuils d'un module de `thresholds.yaml`."""

    def __init__(self, cfg: Config, section: str) -> None:
        self.cfg = cfg
        self.section = section

    def f(self, key: str) -> float:
        return self.cfg.require_float(f"{self.section}.{key}")

    def i(self, key: str) -> int:
        return self.cfg.require_int(f"{self.section}.{key}")

    def raw(self, key: str) -> Any:
        return self.cfg.require(f"{self.section}.{key}")


class VettingTest(Protocol):
    name: str
    version: str

    def applies_to(self, ctx: Any) -> bool: ...

    def run(self, ctx: Any, thresholds: Thresholds) -> TestResult: ...


def hash_inputs(*parts: Any) -> str:
    """Empreinte stable des entrées d'un calcul (empreintes de fichiers, éphéméride, seuils)."""
    h = hashlib.sha256()
    for p in parts:
        if isinstance(p, np.ndarray):
            h.update(np.ascontiguousarray(p).tobytes())
        else:
            h.update(json.dumps(p, sort_keys=True, default=str).encode())
        h.update(b"|")
    return h.hexdigest()


def sigma_diff(a: float, ea: float, b: float, eb: float) -> float:
    """Écart entre deux mesures en unités de leur incertitude combinée."""
    den = float(np.hypot(ea, eb))
    return abs(a - b) / den if den > 0 else float("inf")


def collect(results: Iterable[TestResult]) -> dict[str, TestResult]:
    return {r.test: r for r in results}
