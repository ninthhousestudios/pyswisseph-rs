# SPDX-License-Identifier: AGPL-3.0-or-later
from typing import Never, Self, final

from swisseph_rs.azalt import AzAltDir, HorDir
from swisseph_rs.config import EphemerisConfig
from swisseph_rs.eclipse import (
    EclipseHow,
    EclipseWhere,
    LunarEclipseGlobal,
    LunarEclipseHow,
    LunarEclipseLocal,
    OccultGlobal,
    OccultLocal,
    SolarEclipseGlobal,
    SolarEclipseLocal,
)
from swisseph_rs.crossings import MoonCrossing
from swisseph_rs.flags import (
    CalcFlags,
    EclipseFlags,
    HeliacalFlags,
    NodApsMethod,
    RiseSetFlags,
)
from swisseph_rs.heliacal import (
    HeliacalAngleResult,
    HeliacalEvent,
    HeliacalEventType,
    HeliacalPheno,
    VisLimitResult,
)
from swisseph_rs.houses import HouseResult
from swisseph_rs.phenomena import NodesApsides, OrbitalElements, Phenomena
from swisseph_rs.types import Body, FileData, FileDataKind, HouseSystem

__all__ = [
    "CalcResult",
    "Ephemeris",
    "NodesApsides",
    "OrbitalElements",
    "Phenomena",
    "RiseSetResult",
]

@final
class RiseSetResult:
    time: float
    def __new__(cls, _: Never, /) -> Self: ...

@final
class CalcResult:
    data: tuple[float, float, float, float, float, float]
    flags_used: CalcFlags
    def __new__(cls, _: Never, /) -> Self: ...

@final
class Ephemeris:
    def __new__(cls, config: EphemerisConfig) -> Self: ...
    def config(self) -> EphemerisConfig: ...
    def effective_config(
        self, flags: CalcFlags, config: EphemerisConfig
    ) -> EphemerisConfig: ...
    def leap_seconds(self) -> list[int]: ...
    def delta_t(self, jd_ut: float) -> float: ...
    def get_planet_name(self, body: Body) -> str: ...
    def calc(self, jd_tt: float, body: Body, flags: CalcFlags) -> CalcResult:
        """Calculate positions of a body at a given Julian Day (TT).

        Alias: ``swe_calc``
        """
        ...
    def calc_with_config(
        self, jd_tt: float, body: Body, flags: CalcFlags, config: EphemerisConfig
    ) -> CalcResult:
        """Same as :meth:`calc` but with an explicit config override."""
        ...
    def calc_ut(self, jd_ut: float, body: Body, flags: CalcFlags) -> CalcResult:
        """Calculate positions of a body at a given Julian Day (UT).

        Alias: ``swe_calc_ut``
        """
        ...
    def calc_ut_with_config(
        self, jd_ut: float, body: Body, flags: CalcFlags, config: EphemerisConfig
    ) -> CalcResult:
        """Same as :meth:`calc_ut` but with an explicit config override."""
        ...
    def calc_pctr(
        self, jd_tt: float, body: Body, center: Body, flags: CalcFlags
    ) -> CalcResult:
        """Planetocentric position of body as seen from center.

        Swiss/JPL only (Moshier and body==center both error).

        Alias: ``swe_calc_pctr``
        """
        ...
    def fixstar2(
        self, star: str, jd_tt: float, flags: CalcFlags
    ) -> tuple[str, CalcResult]:
        """Fixed-star position at ``jd_tt`` (TT).

        ``star`` is searched case-insensitively. Returns ``(canonical_name, result)``.

        Alias: ``swe_fixstar2``
        """
        ...
    def fixstar2_with_config(
        self, star: str, jd_tt: float, flags: CalcFlags, config: EphemerisConfig
    ) -> tuple[str, CalcResult]:
        """Same as :meth:`fixstar2` but with an explicit config override."""
        ...
    def fixstar2_ut(
        self, star: str, jd_ut: float, flags: CalcFlags
    ) -> tuple[str, CalcResult]:
        """UT-based :meth:`fixstar2`.

        Alias: ``swe_fixstar2_ut``
        """
        ...
    def fixstar2_mag(self, star: str) -> tuple[str, float]:
        """Magnitude lookup for a star by name. Catalog file only.

        Alias: ``swe_fixstar2_mag``
        """
        ...
    def houses(
        self, tjd_ut: float, geolat: float, geolon: float, hsys: HouseSystem
    ) -> HouseResult:
        """Compute house cusps and angular points at a Julian Day (UT).

        Alias: ``swe_houses``
        """
        ...
    def houses_ex(
        self,
        tjd_ut: float,
        flags: CalcFlags,
        geolat: float,
        geolon: float,
        hsys: HouseSystem,
    ) -> HouseResult:
        """Compute house cusps with flags at a Julian Day (UT).

        Alias: ``swe_houses_ex``
        """
        ...
    def houses_ex2(
        self,
        tjd_ut: float,
        flags: CalcFlags,
        geolat: float,
        geolon: float,
        hsys: HouseSystem,
    ) -> HouseResult:
        """Compute house cusps with flags and speeds at a Julian Day (UT).

        Alias: ``swe_houses_ex2``
        """
        ...
    def gauquelin_sector(
        self,
        t_ut: float,
        body: Body,
        starname: str | None,
        flags: CalcFlags,
        imeth: int,
        geopos: tuple[float, float, float],
        atpress: float,
        attemp: float,
    ) -> float:
        """Gauquelin sector position at a Julian Day (UT).

        Alias: ``swe_gauquelin_sector``
        """
        ...
    def gauquelin_sector_geometric(
        self,
        t_ut: float,
        body: Body,
        starname: str | None,
        imeth: int,
        flags: CalcFlags,
        geolon: float,
        geolat: float,
    ) -> float:
        """Geometric Gauquelin sector (imeth 0 or 1) at a Julian Day (UT).

        Alias: ``swe_gauquelin_sector``
        """
        ...
    def sol_eclipse_where(self, tjd_ut: float, ifl: CalcFlags) -> EclipseWhere:
        """Geographic position of central line of a solar eclipse.

        Alias: ``swe_sol_eclipse_where``
        """
        ...
    def eclipse_how_at(
        self,
        tjd_ut: float,
        ipl: Body,
        starname: str | None,
        ifl: CalcFlags,
        geopos: tuple[float, float, float],
    ) -> EclipseHow:
        """Raw local eclipse/occultation circumstances."""
        ...
    def sol_eclipse_how(
        self,
        tjd_ut: float,
        ifl: CalcFlags,
        geopos: tuple[float, float, float],
    ) -> EclipseHow:
        """Local circumstances of a solar eclipse at a specific observer.

        Alias: ``swe_sol_eclipse_how``
        """
        ...
    def sol_eclipse_when_glob(
        self,
        tjd_start: float,
        ifl: CalcFlags,
        ifltype: EclipseFlags,
        backward: bool,
    ) -> SolarEclipseGlobal:
        """Global solar eclipse search.

        Alias: ``swe_sol_eclipse_when_glob``
        """
        ...
    def sol_eclipse_when_loc(
        self,
        tjd_start: float,
        ifl: CalcFlags,
        geopos: tuple[float, float, float],
        backward: bool,
    ) -> SolarEclipseLocal:
        """Local solar eclipse search.

        Alias: ``swe_sol_eclipse_when_loc``
        """
        ...
    def lun_eclipse_how(
        self,
        tjd_ut: float,
        ifl: CalcFlags,
        geopos: tuple[float, float, float],
    ) -> LunarEclipseHow:
        """Local circumstances of a lunar eclipse.

        Alias: ``swe_lun_eclipse_how``
        """
        ...
    def lun_eclipse_when(
        self,
        tjd_start: float,
        ifl: CalcFlags,
        ifltype: EclipseFlags,
        backward: bool,
    ) -> LunarEclipseGlobal:
        """Global lunar eclipse search.

        Alias: ``swe_lun_eclipse_when``
        """
        ...
    def lun_eclipse_when_loc(
        self,
        tjd_start: float,
        ifl: CalcFlags,
        geopos: tuple[float, float, float],
        backward: bool,
    ) -> LunarEclipseLocal:
        """Local lunar eclipse search.

        Alias: ``swe_lun_eclipse_when_loc``
        """
        ...
    def lun_occult_where(
        self,
        tjd_ut: float,
        body: Body,
        starname: str | None,
        ifl: CalcFlags,
    ) -> EclipseWhere:
        """Geographic position of maximal lunar occultation.

        Alias: ``swe_lun_occult_where``
        """
        ...
    def lun_occult_when_glob(
        self,
        tjd_start: float,
        body: Body,
        starname: str | None,
        ifl: CalcFlags,
        ifltype: EclipseFlags,
        backward: bool,
    ) -> OccultGlobal:
        """Global occultation search.

        Alias: ``swe_lun_occult_when_glob``
        """
        ...
    def lun_occult_when_loc(
        self,
        tjd_start: float,
        body: Body,
        starname: str | None,
        ifl: CalcFlags,
        geopos: tuple[float, float, float],
        backward: bool,
    ) -> OccultLocal:
        """Local occultation search.

        Alias: ``swe_lun_occult_when_loc``
        """
        ...
    def rise_trans_true_hor(
        self,
        tjd_ut: float,
        body: Body,
        starname: str | None,
        epheflag: CalcFlags,
        rsmi: RiseSetFlags,
        geopos: tuple[float, float, float],
        atpress: float,
        attemp: float,
        horhgt: float,
    ) -> RiseSetResult:
        """Rise/set/meridian-transit search with true-horizon altitude.

        Alias: ``swe_rise_trans_true_hor``
        """
        ...
    def rise_trans(
        self,
        tjd_ut: float,
        body: Body,
        starname: str | None,
        epheflag: CalcFlags,
        rsmi: RiseSetFlags,
        geopos: tuple[float, float, float],
        atpress: float,
        attemp: float,
    ) -> RiseSetResult:
        """Rise/set/meridian-transit search (fast algorithm when eligible).

        Alias: ``swe_rise_trans``
        """
        ...
    def solcross(self, x2cross: float, jd_et: float, flags: CalcFlags) -> float:
        """Sun longitude crossing (TT).

        Alias: ``swe_solcross``
        """
        ...
    def solcross_ut(self, x2cross: float, jd_ut: float, flags: CalcFlags) -> float:
        """Sun longitude crossing (UT).

        Alias: ``swe_solcross_ut``
        """
        ...
    def mooncross(self, x2cross: float, jd_et: float, flags: CalcFlags) -> float:
        """Moon longitude crossing (TT).

        Alias: ``swe_mooncross``
        """
        ...
    def mooncross_ut(self, x2cross: float, jd_ut: float, flags: CalcFlags) -> float:
        """Moon longitude crossing (UT).

        Alias: ``swe_mooncross_ut``
        """
        ...
    def mooncross_node(self, jd_et: float, flags: CalcFlags) -> MoonCrossing:
        """Moon node crossing (TT).

        Alias: ``swe_mooncross_node``
        """
        ...
    def mooncross_node_ut(self, jd_ut: float, flags: CalcFlags) -> MoonCrossing:
        """Moon node crossing (UT).

        Alias: ``swe_mooncross_node_ut``
        """
        ...
    def helio_cross(
        self, body: Body, x2cross: float, jd_et: float, flags: CalcFlags, dir: int
    ) -> float:
        """Heliocentric longitude crossing (TT).

        Alias: ``swe_helio_cross``
        """
        ...
    def helio_cross_ut(
        self, body: Body, x2cross: float, jd_ut: float, flags: CalcFlags, dir: int
    ) -> float:
        """Heliocentric longitude crossing (UT).

        Alias: ``swe_helio_cross_ut``
        """
        ...
    def get_ayanamsa_ex(self, jd_tt: float, flags: CalcFlags) -> float:
        """Ayanamsa at ``jd_tt`` (TT), degrees. Nutation added unless NONUT.

        Alias: ``swe_get_ayanamsa_ex``
        """
        ...
    def get_ayanamsa_ex_with_config(
        self, jd_tt: float, flags: CalcFlags, config: EphemerisConfig
    ) -> float:
        """Same as :meth:`get_ayanamsa_ex` but with an explicit config override."""
        ...
    def get_ayanamsa_ut(self, jd_ut: float, flags: CalcFlags) -> float:
        """Ayanamsa at ``jd_ut`` (UT1), degrees. Nutation added unless NONUT.

        Alias: ``swe_get_ayanamsa_ex_ut``
        """
        ...
    def get_ayanamsa(self, jd_tt: float) -> float:
        """Legacy ayanamsa accessor (no nutation) at ``jd_tt`` (TT), degrees.

        Alias: ``swe_get_ayanamsa``
        """
        ...
    def time_equ(self, tjd_ut: float) -> float:
        """Equation of time at ``tjd_ut`` (UT1), returned in days.

        Alias: ``swe_time_equ``
        """
        ...
    def lmt_to_lat(self, tjd_lmt: float, geolon: float) -> float:
        """Convert Local Mean Time to Local Apparent Time.

        Alias: ``swe_lmt_to_lat``
        """
        ...
    def lat_to_lmt(self, tjd_lat: float, geolon: float) -> float:
        """Convert Local Apparent Time to Local Mean Time.

        Alias: ``swe_lat_to_lmt``
        """
        ...
    def azalt(
        self,
        tjd_ut: float,
        dir: AzAltDir,
        geopos: tuple[float, float, float],
        atpress: float,
        attemp: float,
        lapse_rate: float,
        xin: tuple[float, float],
    ) -> tuple[float, float, float]:
        """Ecliptic/equatorial to horizontal coordinates at ``tjd_ut`` (UT).

        Returns ``(azimuth, true_alt, apparent_alt)`` in degrees.

        Alias: ``swe_azalt``
        """
        ...
    def azalt_rev(
        self,
        tjd_ut: float,
        dir: HorDir,
        geopos: tuple[float, float, float],
        xin: tuple[float, float],
    ) -> tuple[float, float]:
        """Horizontal to ecliptic/equatorial coordinates at ``tjd_ut`` (UT).

        Returns ``(lon_or_ra, lat_or_dec)`` in degrees.

        Alias: ``swe_azalt_rev``
        """
        ...
    def pheno(self, tjd_et: float, body: Body, flags: CalcFlags) -> Phenomena:
        """Planetary phenomena at ``tjd_et`` (TT).

        Alias: ``swe_pheno``
        """
        ...
    def pheno_with_config(
        self, tjd_et: float, body: Body, flags: CalcFlags, config: EphemerisConfig
    ) -> Phenomena:
        """Same as :meth:`pheno` but with an explicit config override."""
        ...
    def pheno_ut(self, tjd_ut: float, body: Body, flags: CalcFlags) -> Phenomena:
        """UT-based :meth:`pheno`.

        Alias: ``swe_pheno_ut``
        """
        ...
    def pheno_ut_with_config(
        self, tjd_ut: float, body: Body, flags: CalcFlags, config: EphemerisConfig
    ) -> Phenomena:
        """UT-based :meth:`pheno_with_config`."""
        ...
    def nod_aps(
        self, tjd_et: float, body: Body, flags: CalcFlags, method: NodApsMethod
    ) -> NodesApsides:
        """Nodes and apsides at ``tjd_et`` (TT).

        Alias: ``swe_nod_aps``
        """
        ...
    def nod_aps_ut(
        self, tjd_ut: float, body: Body, flags: CalcFlags, method: NodApsMethod
    ) -> NodesApsides:
        """UT-based :meth:`nod_aps`.

        Alias: ``swe_nod_aps_ut``
        """
        ...
    def get_orbital_elements(
        self, tjd_et: float, body: Body, flags: CalcFlags
    ) -> OrbitalElements:
        """Osculating (Keplerian) orbital elements at ``tjd_et`` (TT).

        Alias: ``swe_get_orbital_elements``
        """
        ...
    def orbit_max_min_true_distance(
        self, tjd_et: float, body: Body, flags: CalcFlags
    ) -> tuple[float, float, float]:
        """Maximum, minimum, and current true distance (AU) at ``tjd_et`` (TT).

        Returns ``(dmax, dmin, dtrue)``.

        Alias: ``swe_orbit_max_min_true_distance``
        """
        ...
    def vis_limit_mag(
        self,
        tjd_ut: float,
        dgeo: list[float],
        datm: list[float],
        dobs: list[float],
        object_name: str,
        epheflag: CalcFlags,
        helflag: HeliacalFlags,
    ) -> VisLimitResult:
        """Limiting visual magnitude at ``tjd_ut`` (UT1).

        Alias: ``swe_vis_limit_mag``
        """
        ...
    def topo_arcus_visionis(
        self,
        tjd_ut: float,
        dgeo: list[float],
        datm: list[float],
        dobs: list[float],
        helflag: HeliacalFlags,
        mag: float,
        azi_obj: float,
        alt_obj: float,
        azi_sun: float,
        azi_moon: float,
        alt_moon: float,
    ) -> float:
        """Topocentric arcus visionis at ``tjd_ut`` (UT1), degrees.

        Alias: ``swe_topo_arcus_visionis``
        """
        ...
    def heliacal_angle(
        self,
        tjd_ut: float,
        dgeo: list[float],
        datm: list[float],
        dobs: list[float],
        helflag: HeliacalFlags,
        mag: float,
        azi_obj: float,
        azi_sun: float,
        azi_moon: float,
        alt_moon: float,
    ) -> HeliacalAngleResult:
        """Heliacal angle (optimal altitude / arcus visionis) at ``tjd_ut`` (UT1).

        Alias: ``swe_heliacal_angle``
        """
        ...
    def heliacal_pheno_ut(
        self,
        tjd_ut: float,
        dgeo: list[float],
        datm: list[float],
        dobs: list[float],
        object_name: str,
        event: HeliacalEventType,
        epheflag: CalcFlags,
        helflag: HeliacalFlags,
    ) -> HeliacalPheno:
        """Heliacal phenomena report at ``tjd_ut`` (UT1).

        Alias: ``swe_heliacal_pheno_ut``
        """
        ...
    def heliacal_ut(
        self,
        tjd_start_ut: float,
        dgeo: list[float],
        datm: list[float],
        dobs: list[float],
        object_name: str,
        event: HeliacalEventType,
        epheflag: CalcFlags,
        helflag: HeliacalFlags,
    ) -> HeliacalEvent:
        """Find the next heliacal event after ``tjd_start_ut`` (UT1).

        Alias: ``swe_heliacal_ut``
        """
        ...
    def file_data(self, kind: FileDataKind, jd: float) -> FileData | None: ...
    def file_data_for_body(self, body: Body, jd: float) -> FileData | None: ...
