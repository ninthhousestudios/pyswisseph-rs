# SPDX-License-Identifier: AGPL-3.0-or-later
from typing import Never, Self, final

from swisseph_rs.ephemeris import Ephemeris
from swisseph_rs.flags import CalcFlags
from swisseph_rs.types import Body

__all__ = ["NodesApsides", "OrbitalElements", "Phenomena", "pheno", "pheno_ut"]

@final
class Phenomena:
    phase_angle: float
    phase: float
    elongation: float
    apparent_diameter: float
    apparent_magnitude: float
    horizontal_parallax: float
    flags_used: CalcFlags
    def __new__(cls, _: Never, /) -> Self: ...

@final
class NodesApsides:
    ascending: tuple[float, float, float, float, float, float]
    descending: tuple[float, float, float, float, float, float]
    perihelion: tuple[float, float, float, float, float, float]
    aphelion: tuple[float, float, float, float, float, float]
    def __new__(cls, _: Never, /) -> Self: ...

@final
class OrbitalElements:
    semi_major_axis: float
    eccentricity: float
    inclination: float
    ascending_node: float
    arg_perihelion: float
    perihelion_lon: float
    mean_anomaly: float
    true_anomaly: float
    eccentric_anomaly: float
    mean_longitude: float
    sidereal_period: float
    mean_daily_motion: float
    tropical_period: float
    synodic_period: float
    perihelion_passage: float
    perihelion_distance: float
    aphelion_distance: float
    def __new__(cls, _: Never, /) -> Self: ...
    def as_array(self) -> list[float]: ...

def pheno(eph: Ephemeris, tjd_et: float, body: Body, flags: CalcFlags) -> Phenomena:
    """Planetary phenomena at ``tjd_et`` (TT): phase angle, phase, elongation,
    apparent diameter/magnitude, horizontal parallax.

    Alias: ``swe_pheno``
    """
    ...

def pheno_ut(eph: Ephemeris, tjd_ut: float, body: Body, flags: CalcFlags) -> Phenomena:
    """UT-based :func:`pheno`.

    Alias: ``swe_pheno_ut``
    """
    ...
