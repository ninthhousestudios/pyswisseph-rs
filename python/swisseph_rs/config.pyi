# SPDX-License-Identifier: AGPL-3.0-or-later
import os
import pathlib
from typing import Self, final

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

__all__ = ["AstroModels", "DeltaTTable", "EphemerisConfig", "TopoPosition"]

@final
class DeltaTTable:
    """External yearly delta-T table (seconds, index 0 = 1620)."""

    @staticmethod
    def load(dir: str | os.PathLike[str]) -> DeltaTTable | None: ...
    @staticmethod
    def parse(contents: bytes) -> DeltaTTable: ...
    def values(self) -> list[float]: ...
    def __eq__(self, other: object, /) -> bool: ...
    def __hash__(self) -> int: ...

@final
class TopoPosition:
    longitude: float
    latitude: float
    altitude: float
    def __new__(
        cls,
        *,
        longitude: float,
        latitude: float,
        altitude: float,
    ) -> Self: ...

@final
class AstroModels:
    delta_t: DeltaTModel
    prec_longterm: PrecessionModel
    prec_shortterm: PrecessionModel
    nutation: NutationModel
    bias: BiasModel
    jplhor_mode: JplHorMode
    jplhora_mode: JplHoraMode
    sidereal_time: SiderealTimeModel
    def __new__(
        cls,
        *,
        delta_t: DeltaTModel | None = ...,
        prec_longterm: PrecessionModel | None = ...,
        prec_shortterm: PrecessionModel | None = ...,
        nutation: NutationModel | None = ...,
        bias: BiasModel | None = ...,
        jplhor_mode: JplHorMode | None = ...,
        jplhora_mode: JplHoraMode | None = ...,
        sidereal_time: SiderealTimeModel | None = ...,
    ) -> Self: ...

@final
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
    delta_t_table: DeltaTTable | None
    extra_leap_seconds: list[int]
    leap_seconds_file: pathlib.Path | None
    asteroid_numbers: list[int]
    planet_moon_numbers: list[int]
    def __new__(
        cls,
        *,
        ephemeris_source: EphemerisSource | None = ...,
        ephe_path: str | os.PathLike[str] | None = ...,
        jpl_filename: str | None = ...,
        sidereal_mode: SiderealMode | None = ...,
        sidereal_t0: float = ...,
        sidereal_ayan_t0: float = ...,
        sidereal_bits: SiderealBits | None = ...,
        sidereal_t0_is_ut: bool = ...,
        topographic: TopoPosition | None = ...,
        astro_models: AstroModels | None = ...,
        tidal_acceleration: float | None = ...,
        delta_t_userdef: float | None = ...,
        delta_t_table: DeltaTTable | None = ...,
        extra_leap_seconds: list[int] = ...,
        leap_seconds_file: str | os.PathLike[str] | None = ...,
        asteroid_numbers: list[int] = ...,
        planet_moon_numbers: list[int] = ...,
    ) -> Self: ...
