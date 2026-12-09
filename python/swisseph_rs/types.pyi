# SPDX-License-Identifier: AGPL-3.0-or-later
from typing import Never, Self, final

__all__ = [
    "BiasModel",
    "Body",
    "CalendarType",
    "DegreeParts",
    "DeltaTModel",
    "EphemerisSource",
    "Epsilon",
    "FictitiousBody",
    "FileData",
    "FileDataKind",
    "FrameTransform",
    "HouseSystem",
    "JplHorMode",
    "JplHoraMode",
    "Nutation",
    "NutationModel",
    "PrecessionDirection",
    "PrecessionModel",
    "SiderealMode",
    "SiderealTimeModel",
    "UtcComponents",
    "UtcToJd",
]

@final
class CalendarType:
    JULIAN: CalendarType
    GREGORIAN: CalendarType
    def __new__(cls, value: int) -> Self: ...
    def __int__(self) -> int: ...
    def __eq__(self, other: object, /) -> bool: ...
    def __hash__(self) -> int: ...

@final
class SiderealMode:
    FAGAN_BRADLEY: SiderealMode
    LAHIRI: SiderealMode
    DE_LUCE: SiderealMode
    RAMAN: SiderealMode
    USHASHASHI: SiderealMode
    KRISHNAMURTI: SiderealMode
    DJWHAL_KHUL: SiderealMode
    YUKTESHWAR: SiderealMode
    JN_BHASIN: SiderealMode
    BABYL_KUGLER1: SiderealMode
    BABYL_KUGLER2: SiderealMode
    BABYL_KUGLER3: SiderealMode
    BABYL_HUBER: SiderealMode
    BABYL_ETPSC: SiderealMode
    ALDEBARAN_15_TAU: SiderealMode
    HIPPARCHOS: SiderealMode
    SASSANIAN: SiderealMode
    GAL_CENT_0_SAG: SiderealMode
    J2000: SiderealMode
    J1900: SiderealMode
    B1950: SiderealMode
    SURYASIDDHANTA: SiderealMode
    SURYASIDDHANTA_MSUN: SiderealMode
    ARYABHATA: SiderealMode
    ARYABHATA_MSUN: SiderealMode
    SS_REVATI: SiderealMode
    SS_CITRA: SiderealMode
    TRUE_CITRA: SiderealMode
    TRUE_REVATI: SiderealMode
    TRUE_PUSHYA: SiderealMode
    GAL_CENT_RGILBRAND: SiderealMode
    GAL_EQU_IAU1958: SiderealMode
    GAL_EQU_TRUE: SiderealMode
    GAL_EQU_MULA: SiderealMode
    GAL_ALIGN_MARDYKS: SiderealMode
    TRUE_MULA: SiderealMode
    GAL_CENT_MULA_WILHELM: SiderealMode
    ARYABHATA_522: SiderealMode
    BABYL_BRITTON: SiderealMode
    TRUE_SHEORAN: SiderealMode
    GAL_CENT_COCHRANE: SiderealMode
    GAL_EQU_FIORENZA: SiderealMode
    VALENS_MOON: SiderealMode
    LAHIRI_1940: SiderealMode
    LAHIRI_VP285: SiderealMode
    KRISHNAMURTI_VP291: SiderealMode
    LAHIRI_ICRC: SiderealMode
    USER: SiderealMode
    def __new__(cls, value: int) -> Self: ...
    def __int__(self) -> int: ...
    def name(self) -> str | None: ...
    def __eq__(self, other: object, /) -> bool: ...
    def __hash__(self) -> int: ...

@final
class FictitiousBody:
    CUPIDO: FictitiousBody
    HADES: FictitiousBody
    ZEUS: FictitiousBody
    KRONOS: FictitiousBody
    APOLLON: FictitiousBody
    ADMETOS: FictitiousBody
    VULKANUS: FictitiousBody
    POSEIDON: FictitiousBody
    ISIS: FictitiousBody
    NIBIRU: FictitiousBody
    HARRINGTON: FictitiousBody
    NEPTUNE_LEVERRIER: FictitiousBody
    NEPTUNE_ADAMS: FictitiousBody
    PLUTO_LOWELL: FictitiousBody
    PLUTO_PICKERING: FictitiousBody
    VULCAN: FictitiousBody
    WHITE_MOON: FictitiousBody
    PROSERPINA: FictitiousBody
    WALDEMATH: FictitiousBody
    def __new__(cls, value: int) -> Self: ...
    def __int__(self) -> int: ...
    def __eq__(self, other: object, /) -> bool: ...
    def __hash__(self) -> int: ...

@final
class FileDataKind:
    PLANET: FileDataKind
    MOON: FileDataKind
    MAIN_ASTEROID: FileDataKind
    ASTEROID: FileDataKind
    PLANET_MOON: FileDataKind
    def __new__(cls, value: int) -> Self: ...
    def __int__(self) -> int: ...
    def __eq__(self, other: object, /) -> bool: ...
    def __hash__(self) -> int: ...

@final
class PrecessionModel:
    IAU_1976: PrecessionModel
    LASKAR_1986: PrecessionModel
    WILL_EPS_LASK: PrecessionModel
    WILLIAMS_1994: PrecessionModel
    SIMON_1994: PrecessionModel
    IAU_2000: PrecessionModel
    BRETAGNON_2003: PrecessionModel
    IAU_2006: PrecessionModel
    VONDRAK_2011: PrecessionModel
    OWEN_1990: PrecessionModel
    NEWCOMB: PrecessionModel
    VONDRAK_OWEN: PrecessionModel
    def __new__(cls, _: Never, /) -> Self: ...
    def __int__(self) -> int: ...
    def __eq__(self, other: object, /) -> bool: ...
    def __hash__(self) -> int: ...

@final
class NutationModel:
    IAU_1980: NutationModel
    IAU_CORR_1987: NutationModel
    IAU_2000A: NutationModel
    IAU_2000B: NutationModel
    WOOLARD: NutationModel
    def __new__(cls, _: Never, /) -> Self: ...
    def __int__(self) -> int: ...
    def __eq__(self, other: object, /) -> bool: ...
    def __hash__(self) -> int: ...

@final
class DeltaTModel:
    STEPHENSON_MORRISON_1984: DeltaTModel
    STEPHENSON_1997: DeltaTModel
    STEPHENSON_MORRISON_2004: DeltaTModel
    ESPENAK_MEEUS_2006: DeltaTModel
    STEPHENSON_ETC_2016: DeltaTModel
    STEPHENSON_ETC_2020: DeltaTModel
    def __new__(cls, _: Never, /) -> Self: ...
    def __int__(self) -> int: ...
    def __eq__(self, other: object, /) -> bool: ...
    def __hash__(self) -> int: ...

@final
class SiderealTimeModel:
    IAU_1976: SiderealTimeModel
    IAU_2006: SiderealTimeModel
    IERS_CONV_2010: SiderealTimeModel
    LONGTERM: SiderealTimeModel
    def __new__(cls, _: Never, /) -> Self: ...
    def __int__(self) -> int: ...
    def __eq__(self, other: object, /) -> bool: ...
    def __hash__(self) -> int: ...

@final
class BiasModel:
    NONE: BiasModel
    IAU_2000: BiasModel
    IAU_2006: BiasModel
    def __new__(cls, _: Never, /) -> Self: ...
    def __int__(self) -> int: ...
    def __eq__(self, other: object, /) -> bool: ...
    def __hash__(self) -> int: ...

@final
class JplHorMode:
    LONG_AGREEMENT: JplHorMode
    def __new__(cls, _: Never, /) -> Self: ...
    def __int__(self) -> int: ...
    def __eq__(self, other: object, /) -> bool: ...
    def __hash__(self) -> int: ...

@final
class JplHoraMode:
    V1: JplHoraMode
    V2: JplHoraMode
    V3: JplHoraMode
    def __new__(cls, _: Never, /) -> Self: ...
    def __int__(self) -> int: ...
    def __eq__(self, other: object, /) -> bool: ...
    def __hash__(self) -> int: ...

@final
class HouseSystem:
    EQUAL: HouseSystem
    ALCABITIUS: HouseSystem
    CAMPANUS: HouseSystem
    EQUAL_MC: HouseSystem
    CARTER: HouseSystem
    GAUQUELIN: HouseSystem
    HORIZON: HouseSystem
    SUNSHINE: HouseSystem
    SUNSHINE_ALT: HouseSystem
    SAVARD_A: HouseSystem
    KOCH: HouseSystem
    PULLEN_SD: HouseSystem
    MORINUS: HouseSystem
    EQUAL_ARIES: HouseSystem
    PORPHYRY: HouseSystem
    PLACIDUS: HouseSystem
    PULLEN_SR: HouseSystem
    REGIOMONTANUS: HouseSystem
    SRIPATI: HouseSystem
    POLICH_PAGE: HouseSystem
    KRUSINSKI_PISA_GOELZER: HouseSystem
    VEHLOW: HouseSystem
    WHOLE_SIGN: HouseSystem
    MERIDIAN: HouseSystem
    APC: HouseSystem
    def __new__(cls, code: int) -> Self: ...
    def __int__(self) -> int: ...
    def to_char(self) -> str: ...
    def name(self) -> str: ...
    def __eq__(self, other: object, /) -> bool: ...
    def __hash__(self) -> int: ...

@final
class EphemerisSource:
    JPL: EphemerisSource
    SWISS: EphemerisSource
    MOSHIER: EphemerisSource
    def __new__(cls, _: Never, /) -> Self: ...
    def __eq__(self, other: object, /) -> bool: ...
    def __hash__(self) -> int: ...

@final
class FrameTransform:
    J2000_TO_GCRS: FrameTransform
    GCRS_TO_J2000: FrameTransform
    def __new__(cls, _: Never, /) -> Self: ...
    def __eq__(self, other: object, /) -> bool: ...
    def __hash__(self) -> int: ...

@final
class PrecessionDirection:
    J2000_TO_DATE: PrecessionDirection
    DATE_TO_J2000: PrecessionDirection
    def __new__(cls, _: Never, /) -> Self: ...
    def __eq__(self, other: object, /) -> bool: ...
    def __hash__(self) -> int: ...

@final
class Body:
    SUN: Body
    MOON: Body
    MERCURY: Body
    VENUS: Body
    MARS: Body
    JUPITER: Body
    SATURN: Body
    URANUS: Body
    NEPTUNE: Body
    PLUTO: Body
    MEAN_NODE: Body
    TRUE_NODE: Body
    MEAN_APOGEE: Body
    OSCU_APOGEE: Body
    EARTH: Body
    CHIRON: Body
    PHOLUS: Body
    CERES: Body
    PALLAS: Body
    JUNO: Body
    VESTA: Body
    INTP_APOGEE: Body
    INTP_PERIGEE: Body
    ECLIPTIC_NUTATION: Body
    def __new__(cls, raw_id: int) -> Self: ...
    def __int__(self) -> int: ...
    @staticmethod
    def asteroid(mpc_number: int) -> Body: ...
    @staticmethod
    def fictitious(raw_id: int) -> Body: ...
    @staticmethod
    def planet_moon(encoded: int) -> Body: ...
    def to_raw_id(self) -> int: ...
    def __eq__(self, other: object, /) -> bool: ...
    def __hash__(self) -> int: ...

@final
class Epsilon:
    eps: float
    sin_eps: float
    cos_eps: float
    def __new__(cls, eps_rad: float) -> Self: ...

@final
class Nutation:
    dpsi: float
    deps: float
    def __new__(cls, dpsi: float, deps: float) -> Self: ...

@final
class DegreeParts:
    degrees: int
    minutes: int
    seconds: int
    second_fraction: float
    sign: int
    def __new__(
        cls,
        degrees: int,
        minutes: int,
        seconds: int,
        second_fraction: float,
        sign: int,
    ) -> Self: ...

@final
class UtcComponents:
    year: int
    month: int
    day: int
    hour: int
    minute: int
    second: float
    def __new__(
        cls,
        year: int,
        month: int,
        day: int,
        hour: int,
        minute: int,
        second: float,
    ) -> Self: ...

@final
class FileData:
    path: str
    start_jd: float
    end_jd: float
    denum: int
    def __new__(cls, path: str, start_jd: float, end_jd: float, denum: int) -> Self: ...

@final
class UtcToJd:
    tt: float
    ut1: float
    def __new__(cls, tt: float, ut1: float) -> Self: ...
