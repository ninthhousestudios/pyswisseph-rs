# SPDX-License-Identifier: AGPL-3.0-or-later
from swisseph_rs.config import AstroModels, EphemerisConfig
from swisseph_rs.flags import CalcFlags

__all__ = [
    "get_aya_correction",
    "get_ayanamsa_ex",
    "get_ayanamsa_ex_nut",
    "get_ayanamsa_with_speed",
]

def get_ayanamsa_ex(
    config: EphemerisConfig, jd_tt: float, flags: CalcFlags, models: AstroModels
) -> float:
    """Core ayanamsa computation (no nutation).

    Alias: ``swi_get_ayanamsa_ex``
    """
    ...

def get_aya_correction(
    config: EphemerisConfig, flags: CalcFlags, models: AstroModels
) -> float:
    """Precession-model correction; 0 when not applicable."""
    ...

def get_ayanamsa_ex_nut(
    config: EphemerisConfig, jd_tt: float, flags: CalcFlags, models: AstroModels
) -> float:
    """Public ayanamsa with nutation added (unless NONUT).

    Alias: ``swe_get_ayanamsa_ex``
    """
    ...

def get_ayanamsa_with_speed(
    config: EphemerisConfig, jd_tt: float, flags: CalcFlags, models: AstroModels
) -> tuple[float, float]:
    """Ayanamsa with speed: ``(ayanamsa_deg, speed_deg_per_day)``.

    Alias: ``swi_get_ayanamsa_with_speed``
    """
    ...
