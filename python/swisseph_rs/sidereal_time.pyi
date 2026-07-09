# SPDX-License-Identifier: AGPL-3.0-or-later
from swisseph_rs.config import EphemerisConfig

__all__ = ["sidereal_time", "sidereal_time0"]

def sidereal_time0(
    tjd_ut: float, eps: float, nut: float, config: EphemerisConfig
) -> float:
    """Greenwich Apparent Sidereal Time from pre-computed obliquity and nutation.

    Returns hours in [0, 24).

    Alias: ``swe_sidtime0``
    """
    ...

def sidereal_time(tjd_ut: float, config: EphemerisConfig) -> float:
    """Greenwich Apparent Sidereal Time with automatic obliquity/nutation.

    Returns hours in [0, 24).

    Alias: ``swe_sidtime``
    """
    ...
