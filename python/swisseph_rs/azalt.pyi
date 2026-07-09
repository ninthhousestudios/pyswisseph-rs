# SPDX-License-Identifier: AGPL-3.0-or-later
from typing import Never, Self, final

__all__ = [
    "AzAltDir",
    "HorDir",
    "RefracDir",
    "azalt",
    "azalt_rev",
    "refrac",
    "refrac_extended",
]

@final
class RefracDir:
    TRUE_TO_APP: RefracDir
    APP_TO_TRUE: RefracDir
    def __new__(cls, _: Never, /) -> Self: ...

@final
class AzAltDir:
    ECL_TO_HOR: AzAltDir
    EQU_TO_HOR: AzAltDir
    def __new__(cls, _: Never, /) -> Self: ...

@final
class HorDir:
    HOR_TO_ECL: HorDir
    HOR_TO_EQU: HorDir
    def __new__(cls, _: Never, /) -> Self: ...

def refrac(inalt: float, atpress: float, attemp: float, dir: RefracDir) -> float:
    """Atmospheric refraction: true to/from apparent altitude.

    Alias: ``swe_refrac``
    """
    ...

def refrac_extended(
    inalt: float,
    geoalt: float,
    atpress: float,
    attemp: float,
    lapse_rate: float,
    dir: RefracDir,
) -> tuple[float, float, float, float, float]:
    """Extended refraction with dip and lapse rate.

    Returns ``(result, true_alt, apparent_alt, refraction, horizon_dip)``.

    Alias: ``swe_refrac_extended``
    """
    ...

def azalt(
    dir: AzAltDir,
    armc: float,
    eps_true: float,
    geopos: tuple[float, float, float],
    atpress: float,
    attemp: float,
    lapse_rate: float,
    xin: tuple[float, float],
) -> tuple[float, float, float]:
    """Ecliptic/equatorial to horizontal (pure geometry).

    Returns ``(azimuth, true_alt, apparent_alt)`` in degrees.

    Alias: ``swe_azalt`` (geometry core)
    """
    ...

def azalt_rev(
    dir: HorDir,
    armc: float,
    eps_true: float,
    geolat: float,
    xin: tuple[float, float],
) -> tuple[float, float]:
    """Horizontal to ecliptic/equatorial (pure geometry).

    Returns ``(lon_or_ra, lat_or_dec)`` in degrees.

    Alias: ``swe_azalt_rev`` (geometry core)
    """
    ...
