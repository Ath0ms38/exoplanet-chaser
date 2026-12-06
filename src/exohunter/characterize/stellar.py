"""Paramètres stellaires depuis Gaia DR4 (table ap_xp : GSP-Phot et FLAME)."""

from __future__ import annotations

import math
from collections.abc import Mapping
from dataclasses import dataclass

RHO_SUN = 1.408  # g/cm³


def _num(row: Mapping[str, object], key: str) -> float | None:
    v = row.get(key)
    if v is None:
        return None
    try:
        x = float(v)  # type: ignore[arg-type]
    except (TypeError, ValueError):
        return None
    return x if math.isfinite(x) else None


@dataclass(frozen=True)
class StellarParams:
    teff: float | None
    logg: float | None
    mh: float | None
    radius: float | None  # Rsun
    radius_err: float | None
    mass: float | None  # Msun
    mass_err: float | None

    @classmethod
    def from_row(cls, row: Mapping[str, object]) -> StellarParams:
        def half_width(lo: str, hi: str) -> float | None:
            a, b = _num(row, lo), _num(row, hi)
            return 0.5 * (b - a) if a is not None and b is not None else None

        return cls(
            _num(row, "teff_gspphot"),
            _num(row, "logg_gspphot"),
            _num(row, "mh_gspphot"),
            _num(row, "radius_flame"),
            half_width("radius_flame_lower", "radius_flame_upper"),
            _num(row, "mass_flame"),
            half_width("mass_flame_lower", "mass_flame_upper"),
        )

    @property
    def density(self) -> tuple[float, float] | None:
        """ρ* en g/cm³ et son incertitude (propagation au premier ordre)."""
        if not (self.mass and self.radius):
            return None
        rho = RHO_SUN * self.mass / self.radius**3
        rel = math.hypot((self.mass_err or 0) / self.mass, 3 * (self.radius_err or 0) / self.radius)
        return rho, rho * rel

    def leo_star(self) -> dict[str, float] | None:
        """Dictionnaire attendu par LEO-Vetter, ou None s'il manque une valeur."""
        if None in (self.teff, self.logg, self.radius, self.mass, self.radius_err, self.mass_err):
            return None
        try:
            from leo_vetter.stellar import quadratic_ldc

            u1, u2 = quadratic_ldc(self.teff, self.logg)
        except Exception:
            return None
        dens = self.density
        assert dens is not None
        return {
            "u1": float(u1),
            "u2": float(u2),
            "rad": float(self.radius),  # type: ignore[arg-type]
            "e_rad": float(self.radius_err),  # type: ignore[arg-type]
            "mass": float(self.mass),  # type: ignore[arg-type]
            "e_mass": float(self.mass_err),  # type: ignore[arg-type]
            "Teff": float(self.teff),  # type: ignore[arg-type]
            "e_Teff": 100.0,
            "rho": dens[0],
        }
