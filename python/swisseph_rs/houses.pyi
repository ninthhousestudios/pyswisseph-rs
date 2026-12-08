# SPDX-License-Identifier: AGPL-3.0-or-later
from typing import Never, Self, final

from swisseph_rs.config import AstroModels
from swisseph_rs.types import HouseSystem

__all__ = [
    "AscMc",
    "HouseResult",
    "house_pos",
    "houses_armc",
    "sidereal_houses_ecl_t0",
    "sidereal_houses_ssypl",
    "sidereal_houses_trad",
]

@final
class AscMc:
    ascendant: float
    mc: float
    armc: float
    vertex: float
    equatorial_ascendant: float
    coascendant_koch: float
    coascendant_munkasey: float
    polar_ascendant: float
    def __new__(cls, _: Never, /) -> Self: ...
    def as_array(self) -> list[float]: ...

@final
class HouseResult:
    cusps: list[float]
    cusp_speeds: list[float]
    ascmc: AscMc
    ascmc_speeds: AscMc
    def __new__(cls, _: Never, /) -> Self: ...

def houses_armc(
    armc: float,
    geolat: float,
    eps: float,
    hsys: HouseSystem,
    sundec: float | None = None,
) -> HouseResult:
    """Compute house cusps from ARMC (no Ephemeris needed).

    Alias: ``swe_houses_armc_ex2``
    """
    ...

def sidereal_houses_trad(
    armc: float,
    geolat: float,
    eps: float,
    hsys: HouseSystem,
    sundec: float | None,
    ayanamsa: float,
    ayanamsa_rate: float,
) -> HouseResult:
    """Tropical houses via houses_armc, then shift by ayanamsa."""
    ...

def sidereal_houses_ecl_t0(
    tjde: float,
    nonut: bool,
    armc: float,
    eps: float,
    nutlo: tuple[float, float],
    lat: float,
    hsys: HouseSystem,
    sundec: float | None,
    t0: float,
    ayan_t0: float,
    models: AstroModels,
) -> HouseResult:
    """Sidereal houses projected onto the ecliptic of the ayanamsa epoch."""
    ...

def sidereal_houses_ssypl(
    tjde: float,
    nonut: bool,
    armc: float,
    eps: float,
    nutlo: tuple[float, float],
    lat: float,
    hsys: HouseSystem,
    sundec: float | None,
    t0: float,
    ayan_t0: float,
    models: AstroModels,
) -> HouseResult:
    """Sidereal houses projected onto the solar-system invariable plane."""
    ...

def house_pos(
    armc: float,
    geolat: float,
    eps: float,
    hsys: HouseSystem,
    xpin: tuple[float, float],
    sundec: float | None = None,
) -> float:
    """Continuous house position (1.0..13.0) for a given ecliptic point.

    ``xpin`` is ``(ecliptic_longitude, ecliptic_latitude)`` in degrees.

    Alias: ``swe_house_pos``
    """
    ...
