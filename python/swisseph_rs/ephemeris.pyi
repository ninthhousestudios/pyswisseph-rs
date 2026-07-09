from swisseph_rs.azalt import AzAltDir, HorDir
from swisseph_rs.config import EphemerisConfig
from swisseph_rs.flags import CalcFlags
from swisseph_rs.houses import HouseResult
from swisseph_rs.types import Body, FileData, FileDataKind, HouseSystem

class CalcResult:
    data: tuple[float, float, float, float, float, float]
    flags_used: CalcFlags

class Ephemeris:
    def __init__(self, config: EphemerisConfig) -> None: ...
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
    def calc_ut(self, jd_ut: float, body: Body, flags: CalcFlags) -> CalcResult:
        """Calculate positions of a body at a given Julian Day (UT).

        Alias: ``swe_calc_ut``
        """
        ...
    def calc_pctr(
        self, jd_tt: float, body: Body, center: Body, flags: CalcFlags
    ) -> CalcResult:
        """Planetocentric position of body as seen from center.

        Swiss/JPL only (Moshier and body==center both error).

        Alias: ``swe_calc_pctr``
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
    def file_data(self, kind: FileDataKind, jd: float) -> FileData | None: ...
    def file_data_for_body(self, body: Body, jd: float) -> FileData | None: ...
