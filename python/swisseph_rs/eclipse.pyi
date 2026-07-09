# SPDX-License-Identifier: AGPL-3.0-or-later
from typing import Never, Self, final

from swisseph_rs.flags import EclipseFlags

__all__ = [
    "EclipseHow",
    "EclipseWhere",
    "LunarEclipseGlobal",
    "LunarEclipseHow",
    "LunarEclipseLocal",
    "OccultGlobal",
    "OccultLocal",
    "SolarEclipseGlobal",
    "SolarEclipseLocal",
]

@final
class EclipseWhere:
    central_longitude: float
    central_latitude: float
    core_diameter_km: float
    penumbra_diameter_km: float
    shadow_axis_distance_km: float
    umbra_diameter_fundamental_km: float
    penumbra_diameter_fundamental_km: float
    cos_umbra_half_angle: float
    cos_penumbra_half_angle: float
    flags: EclipseFlags
    def __new__(cls, _: Never, /) -> Self: ...

@final
class EclipseHow:
    magnitude: float
    diameter_ratio: float
    obscuration: float
    core_diameter_km: float
    azimuth: float
    true_altitude: float
    apparent_altitude: float
    elongation: float
    nasa_magnitude: float
    saros_series: float
    saros_member: float
    flags: EclipseFlags
    def __new__(cls, _: Never, /) -> Self: ...

@final
class SolarEclipseGlobal:
    time_maximum: float
    time_ra_conjunction: float
    time_begin: float
    time_end: float
    time_totality_begin: float
    time_totality_end: float
    time_centerline_begin: float
    time_centerline_end: float
    flags: EclipseFlags
    def __new__(cls, _: Never, /) -> Self: ...

@final
class SolarEclipseLocal:
    time_maximum: float
    time_first_contact: float
    time_second_contact: float
    time_third_contact: float
    time_fourth_contact: float
    time_sunrise: float
    time_sunset: float
    attr: EclipseHow
    flags: EclipseFlags
    def __new__(cls, _: Never, /) -> Self: ...

@final
class LunarEclipseHow:
    umbral_magnitude: float
    penumbral_magnitude: float
    azimuth: float
    true_altitude: float
    apparent_altitude: float
    distance_from_opposition: float
    saros_series: float
    saros_member: float
    flags: EclipseFlags
    def __new__(cls, _: Never, /) -> Self: ...

@final
class LunarEclipseGlobal:
    time_maximum: float
    time_partial_begin: float
    time_partial_end: float
    time_totality_begin: float
    time_totality_end: float
    time_penumbral_begin: float
    time_penumbral_end: float
    flags: EclipseFlags
    def __new__(cls, _: Never, /) -> Self: ...

@final
class LunarEclipseLocal:
    time_maximum: float
    time_partial_begin: float
    time_partial_end: float
    time_totality_begin: float
    time_totality_end: float
    time_penumbral_begin: float
    time_penumbral_end: float
    time_moonrise: float
    time_moonset: float
    attr: LunarEclipseHow
    flags: EclipseFlags
    def __new__(cls, _: Never, /) -> Self: ...

@final
class OccultGlobal:
    time_maximum: float
    time_ra_conjunction: float
    time_begin: float
    time_end: float
    time_totality_begin: float
    time_totality_end: float
    time_centerline_begin: float
    time_centerline_end: float
    flags: EclipseFlags
    def __new__(cls, _: Never, /) -> Self: ...

@final
class OccultLocal:
    time_maximum: float
    time_first_contact: float
    time_second_contact: float
    time_third_contact: float
    time_fourth_contact: float
    time_rise: float
    time_set: float
    attr: EclipseHow
    flags: EclipseFlags
    def __new__(cls, _: Never, /) -> Self: ...
