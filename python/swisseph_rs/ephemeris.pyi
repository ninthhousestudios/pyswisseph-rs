from swisseph_rs.config import EphemerisConfig
from swisseph_rs.flags import CalcFlags
from swisseph_rs.types import Body, FileData, FileDataKind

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
    def file_data(self, kind: FileDataKind, jd: float) -> FileData | None: ...
    def file_data_for_body(self, body: Body, jd: float) -> FileData | None: ...
