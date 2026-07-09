# SPDX-License-Identifier: AGPL-3.0-or-later
from typing import Never, Self, final

from swisseph_rs.ephemeris import Ephemeris
from swisseph_rs.flags import CalcFlags
from swisseph_rs.types import Body

__all__ = [
    "MoonCrossing",
    "helio_cross",
    "helio_cross_ut",
    "mooncross",
    "mooncross_node",
    "mooncross_node_ut",
    "mooncross_ut",
    "solcross",
    "solcross_ut",
]

@final
class MoonCrossing:
    jd: float
    longitude: float
    latitude: float
    def __new__(cls, _: Never, /) -> Self: ...

def solcross(eph: Ephemeris, x2cross: float, jd_et: float, flags: CalcFlags) -> float:
    """Sun longitude crossing (TT).

    Alias: ``swe_solcross``
    """
    ...

def solcross_ut(
    eph: Ephemeris, x2cross: float, jd_ut: float, flags: CalcFlags
) -> float:
    """Sun longitude crossing (UT).

    Alias: ``swe_solcross_ut``
    """
    ...

def mooncross(eph: Ephemeris, x2cross: float, jd_et: float, flags: CalcFlags) -> float:
    """Moon longitude crossing (TT).

    Alias: ``swe_mooncross``
    """
    ...

def mooncross_ut(
    eph: Ephemeris, x2cross: float, jd_ut: float, flags: CalcFlags
) -> float:
    """Moon longitude crossing (UT).

    Alias: ``swe_mooncross_ut``
    """
    ...

def mooncross_node(eph: Ephemeris, jd_et: float, flags: CalcFlags) -> MoonCrossing:
    """Moon node crossing (TT).

    Alias: ``swe_mooncross_node``
    """
    ...

def mooncross_node_ut(eph: Ephemeris, jd_ut: float, flags: CalcFlags) -> MoonCrossing:
    """Moon node crossing (UT).

    Alias: ``swe_mooncross_node_ut``
    """
    ...

def helio_cross(
    eph: Ephemeris,
    body: Body,
    x2cross: float,
    jd_et: float,
    flags: CalcFlags,
    dir: int,
) -> float:
    """Heliocentric longitude crossing (TT).

    Alias: ``swe_helio_cross``
    """
    ...

def helio_cross_ut(
    eph: Ephemeris,
    body: Body,
    x2cross: float,
    jd_ut: float,
    flags: CalcFlags,
    dir: int,
) -> float:
    """Heliocentric longitude crossing (UT).

    Alias: ``swe_helio_cross_ut``
    """
    ...
