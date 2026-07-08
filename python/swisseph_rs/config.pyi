import os
import pathlib

from swisseph_rs.flags import SiderealBits
from swisseph_rs.types import (
    BiasModel,
    DeltaTModel,
    EphemerisSource,
    JplHorMode,
    JplHoraMode,
    NutationModel,
    PrecessionModel,
    SiderealMode,
    SiderealTimeModel,
)

class TopoPosition:
    longitude: float
    latitude: float
    altitude: float
    def __init__(
        self,
        *,
        longitude: float,
        latitude: float,
        altitude: float,
    ) -> None: ...

class AstroModels:
    delta_t: DeltaTModel
    prec_longterm: PrecessionModel
    prec_shortterm: PrecessionModel
    nutation: NutationModel
    bias: BiasModel
    jplhor_mode: JplHorMode
    jplhora_mode: JplHoraMode
    sidereal_time: SiderealTimeModel
    def __init__(
        self,
        *,
        delta_t: DeltaTModel = ...,
        prec_longterm: PrecessionModel = ...,
        prec_shortterm: PrecessionModel = ...,
        nutation: NutationModel = ...,
        bias: BiasModel = ...,
        jplhor_mode: JplHorMode = ...,
        jplhora_mode: JplHoraMode = ...,
        sidereal_time: SiderealTimeModel = ...,
    ) -> None: ...

class EphemerisConfig:
    ephemeris_source: EphemerisSource
    ephe_path: pathlib.Path | None
    jpl_filename: str | None
    sidereal_mode: SiderealMode | None
    sidereal_t0: float
    sidereal_ayan_t0: float
    sidereal_bits: SiderealBits
    sidereal_t0_is_ut: bool
    topographic: TopoPosition | None
    astro_models: AstroModels
    tidal_acceleration: float | None
    delta_t_userdef: float | None
    extra_leap_seconds: list[int]
    leap_seconds_file: pathlib.Path | None
    asteroid_numbers: list[int]
    planet_moon_numbers: list[int]
    def __init__(
        self,
        *,
        ephemeris_source: EphemerisSource = ...,
        ephe_path: str | os.PathLike[str] | None = ...,
        jpl_filename: str | None = ...,
        sidereal_mode: SiderealMode | None = ...,
        sidereal_t0: float = ...,
        sidereal_ayan_t0: float = ...,
        sidereal_bits: SiderealBits = ...,
        sidereal_t0_is_ut: bool = ...,
        topographic: TopoPosition | None = ...,
        astro_models: AstroModels = ...,
        tidal_acceleration: float | None = ...,
        delta_t_userdef: float | None = ...,
        extra_leap_seconds: list[int] = ...,
        leap_seconds_file: str | os.PathLike[str] | None = ...,
        asteroid_numbers: list[int] = ...,
        planet_moon_numbers: list[int] = ...,
    ) -> None: ...
