// SPDX-License-Identifier: AGPL-3.0-or-later
// Copyright (C) 2026 Ninth House Studios

use pyo3::prelude::*;

macro_rules! int_enum_pyclass {
    (
        $wrapper:ident wraps $inner:path {
            $($py_name:ident => $variant:ident),* $(,)?
        }
        $(extra { $($extra:tt)* })?
    ) => {
        #[pyclass(frozen, eq, hash)]
        #[derive(Clone, Copy, PartialEq, Eq, Hash)]
        pub struct $wrapper(pub(crate) $inner);

        #[pymethods]
        impl $wrapper {
            #[new]
            fn py_new(py: Python<'_>, value: i32) -> PyResult<Self> {
                <$inner>::try_from(value)
                    .map(Self)
                    .map_err(|e| crate::errors::to_pyerr(py, e))
            }

            $(
                #[classattr]
                #[allow(non_snake_case)]
                fn $py_name() -> Self { Self(<$inner>::$variant) }
            )*

            fn __int__(&self) -> i32 { self.0 as i32 }

            fn __repr__(&self) -> String { self.to_string() }

            $($($extra)*)?
        }

        impl std::fmt::Display for $wrapper {
            fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
                $(if self.0 == <$inner>::$variant {
                    return write!(f, concat!(stringify!($wrapper), ".{}"), stringify!($py_name));
                })*
                write!(f, concat!(stringify!($wrapper), "({})"), self.0 as i32)
            }
        }
    };
}

macro_rules! repr_enum_pyclass {
    (
        $wrapper:ident wraps $inner:path {
            $($py_name:ident => $variant:ident),* $(,)?
        }
    ) => {
        #[pyclass(frozen, eq, hash)]
        #[derive(Clone, Copy, PartialEq, Eq, Hash)]
        pub struct $wrapper(pub(crate) $inner);

        #[pymethods]
        impl $wrapper {
            $(
                #[classattr]
                #[allow(non_snake_case)]
                fn $py_name() -> Self { Self(<$inner>::$variant) }
            )*

            fn __int__(&self) -> i32 { self.0 as i32 }

            fn __repr__(&self) -> String { self.to_string() }
        }

        impl std::fmt::Display for $wrapper {
            fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
                $(if self.0 == <$inner>::$variant {
                    return write!(f, concat!(stringify!($wrapper), ".{}"), stringify!($py_name));
                })*
                write!(f, concat!(stringify!($wrapper), "({})"), self.0 as i32)
            }
        }
    };
}

// ---------------------------------------------------------------------------
// repr(i32) enums
// ---------------------------------------------------------------------------

int_enum_pyclass!(CalendarType wraps swisseph::types::CalendarType {
    JULIAN => Julian,
    GREGORIAN => Gregorian,
});

int_enum_pyclass!(SiderealMode wraps swisseph::types::SiderealMode {
    FAGAN_BRADLEY => FaganBradley,
    LAHIRI => Lahiri,
    DE_LUCE => DeLuce,
    RAMAN => Raman,
    USHASHASHI => Ushashashi,
    KRISHNAMURTI => Krishnamurti,
    DJWHAL_KHUL => DjwhalKhul,
    YUKTESHWAR => Yukteshwar,
    JN_BHASIN => JnBhasin,
    BABYL_KUGLER1 => BabylKugler1,
    BABYL_KUGLER2 => BabylKugler2,
    BABYL_KUGLER3 => BabylKugler3,
    BABYL_HUBER => BabylHuber,
    BABYL_ETPSC => BabylEtpsc,
    ALDEBARAN_15_TAU => Aldebaran15Tau,
    HIPPARCHOS => Hipparchos,
    SASSANIAN => Sassanian,
    GAL_CENT_0_SAG => GalCent0Sag,
    J2000 => J2000,
    J1900 => J1900,
    B1950 => B1950,
    SURYASIDDHANTA => Suryasiddhanta,
    SURYASIDDHANTA_MSUN => SuryasiddhantaMsun,
    ARYABHATA => Aryabhata,
    ARYABHATA_MSUN => AryabhataMsun,
    SS_REVATI => SsRevati,
    SS_CITRA => SsCitra,
    TRUE_CITRA => TrueCitra,
    TRUE_REVATI => TrueRevati,
    TRUE_PUSHYA => TruePushya,
    GAL_CENT_RGILBRAND => GalCentRgilbrand,
    GAL_EQU_IAU1958 => GalEquIau1958,
    GAL_EQU_TRUE => GalEquTrue,
    GAL_EQU_MULA => GalEquMula,
    GAL_ALIGN_MARDYKS => GalAlignMardyks,
    TRUE_MULA => TrueMula,
    GAL_CENT_MULA_WILHELM => GalCentMulaWilhelm,
    ARYABHATA_522 => Aryabhata522,
    BABYL_BRITTON => BabylBritton,
    TRUE_SHEORAN => TrueSheoran,
    GAL_CENT_COCHRANE => GalCentCochrane,
    GAL_EQU_FIORENZA => GalEquFiorenza,
    VALENS_MOON => ValensMoon,
    LAHIRI_1940 => Lahiri1940,
    LAHIRI_VP285 => LahiriVp285,
    KRISHNAMURTI_VP291 => KrishnamurtiVp291,
    LAHIRI_ICRC => LahiriIcrc,
    USER => User,
} extra {
    fn name(&self) -> Option<&'static str> { self.0.name() }
});

int_enum_pyclass!(FictitiousBody wraps swisseph::types::FictitiousBody {
    CUPIDO => Cupido,
    HADES => Hades,
    ZEUS => Zeus,
    KRONOS => Kronos,
    APOLLON => Apollon,
    ADMETOS => Admetos,
    VULKANUS => Vulkanus,
    POSEIDON => Poseidon,
    ISIS => Isis,
    NIBIRU => Nibiru,
    HARRINGTON => Harrington,
    NEPTUNE_LEVERRIER => NeptuneLeverrier,
    NEPTUNE_ADAMS => NeptuneAdams,
    PLUTO_LOWELL => PlutoLowell,
    PLUTO_PICKERING => PlutoPickering,
    VULCAN => Vulcan,
    WHITE_MOON => WhiteMoon,
    PROSERPINA => Proserpina,
    WALDEMATH => Waldemath,
});

int_enum_pyclass!(FileDataKind wraps swisseph::types::FileDataKind {
    PLANET => Planet,
    MOON => Moon,
    MAIN_ASTEROID => MainAsteroid,
    ASTEROID => Asteroid,
    PLANET_MOON => PlanetMoon,
});

repr_enum_pyclass!(PrecessionModel wraps swisseph::types::PrecessionModel {
    IAU_1976 => IAU1976,
    LASKAR_1986 => Laskar1986,
    WILL_EPS_LASK => WillEpsLask,
    WILLIAMS_1994 => Williams1994,
    SIMON_1994 => Simon1994,
    IAU_2000 => IAU2000,
    BRETAGNON_2003 => Bretagnon2003,
    IAU_2006 => IAU2006,
    VONDRAK_2011 => Vondrak2011,
    OWEN_1990 => Owen1990,
    NEWCOMB => Newcomb,
    VONDRAK_OWEN => VondrakOwen,
});

repr_enum_pyclass!(NutationModel wraps swisseph::types::NutationModel {
    IAU_1980 => IAU1980,
    IAU_CORR_1987 => IAUCorr1987,
    IAU_2000A => IAU2000A,
    IAU_2000B => IAU2000B,
    WOOLARD => Woolard,
});

repr_enum_pyclass!(DeltaTModel wraps swisseph::types::DeltaTModel {
    STEPHENSON_MORRISON_1984 => StephensonMorrison1984,
    STEPHENSON_1997 => Stephenson1997,
    STEPHENSON_MORRISON_2004 => StephensonMorrison2004,
    ESPENAK_MEEUS_2006 => EspenakMeeus2006,
    STEPHENSON_ETC_2016 => StephensonEtc2016,
    STEPHENSON_ETC_2020 => StephensonEtc2020,
});

repr_enum_pyclass!(SiderealTimeModel wraps swisseph::types::SiderealTimeModel {
    IAU_1976 => IAU1976,
    IAU_2006 => IAU2006,
    IERS_CONV_2010 => IersConv2010,
    LONGTERM => Longterm,
});

repr_enum_pyclass!(BiasModel wraps swisseph::types::BiasModel {
    NONE => None,
    IAU_2000 => IAU2000,
    IAU_2006 => IAU2006,
});

repr_enum_pyclass!(JplHorMode wraps swisseph::types::JplHorMode {
    LONG_AGREEMENT => LongAgreement,
});

repr_enum_pyclass!(JplHoraMode wraps swisseph::types::JplHoraMode {
    V1 => V1,
    V2 => V2,
    V3 => V3,
});

// ---------------------------------------------------------------------------
// Azalt direction enums
// ---------------------------------------------------------------------------

macro_rules! repr_enum_pyclass_no_hash {
    (
        $wrapper:ident wraps $inner:path {
            $($py_name:ident => $variant:ident),* $(,)?
        }
    ) => {
        #[pyclass(frozen, eq)]
        #[derive(Clone, Copy, PartialEq, Eq)]
        pub struct $wrapper(pub(crate) $inner);

        #[pymethods]
        impl $wrapper {
            $(
                #[classattr]
                #[allow(non_snake_case)]
                fn $py_name() -> Self { Self(<$inner>::$variant) }
            )*

            fn __int__(&self) -> i32 { self.0 as i32 }

            fn __repr__(&self) -> String { self.to_string() }
        }

        impl std::fmt::Display for $wrapper {
            fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
                $(if self.0 == <$inner>::$variant {
                    return write!(f, concat!(stringify!($wrapper), ".{}"), stringify!($py_name));
                })*
                write!(f, concat!(stringify!($wrapper), "({})"), self.0 as i32)
            }
        }
    };
}

repr_enum_pyclass_no_hash!(RefracDir wraps swisseph::azalt::RefracDir {
    TRUE_TO_APP => TrueToApp,
    APP_TO_TRUE => AppToTrue,
});

repr_enum_pyclass_no_hash!(AzAltDir wraps swisseph::azalt::AzAltDir {
    ECL_TO_HOR => EclToHor,
    EQU_TO_HOR => EquToHor,
});

repr_enum_pyclass_no_hash!(HorDir wraps swisseph::azalt::HorDir {
    HOR_TO_ECL => HorToEcl,
    HOR_TO_EQU => HorToEqu,
});

// ---------------------------------------------------------------------------
// HouseSystem — TryFrom<u8> (ASCII char code), not i32
// ---------------------------------------------------------------------------

#[pyclass(frozen, eq, hash)]
#[derive(Clone, Copy, PartialEq, Eq, Hash)]
pub struct HouseSystem(pub(crate) swisseph::types::HouseSystem);

#[pymethods]
impl HouseSystem {
    #[new]
    fn py_new(py: Python<'_>, code: u8) -> PyResult<Self> {
        swisseph::types::HouseSystem::try_from(code)
            .map(Self)
            .map_err(|e| crate::errors::to_pyerr(py, e))
    }

    #[allow(clippy::wrong_self_convention)]
    fn to_char(&self) -> String {
        String::from(self.0.to_char() as char)
    }

    fn name(&self) -> &'static str {
        self.0.name()
    }

    fn __int__(&self) -> u8 {
        self.0.to_char()
    }

    #[classattr]
    #[allow(non_snake_case)]
    fn EQUAL() -> Self {
        Self(swisseph::types::HouseSystem::Equal)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn ALCABITIUS() -> Self {
        Self(swisseph::types::HouseSystem::Alcabitius)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn CAMPANUS() -> Self {
        Self(swisseph::types::HouseSystem::Campanus)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn EQUAL_MC() -> Self {
        Self(swisseph::types::HouseSystem::EqualMC)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn CARTER() -> Self {
        Self(swisseph::types::HouseSystem::Carter)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn GAUQUELIN() -> Self {
        Self(swisseph::types::HouseSystem::Gauquelin)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn HORIZON() -> Self {
        Self(swisseph::types::HouseSystem::Horizon)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn SUNSHINE() -> Self {
        Self(swisseph::types::HouseSystem::Sunshine)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn SUNSHINE_ALT() -> Self {
        Self(swisseph::types::HouseSystem::SunshineAlt)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn SAVARD_A() -> Self {
        Self(swisseph::types::HouseSystem::SavardA)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn KOCH() -> Self {
        Self(swisseph::types::HouseSystem::Koch)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn PULLEN_SD() -> Self {
        Self(swisseph::types::HouseSystem::PullenSD)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn MORINUS() -> Self {
        Self(swisseph::types::HouseSystem::Morinus)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn EQUAL_ARIES() -> Self {
        Self(swisseph::types::HouseSystem::EqualAries)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn PORPHYRY() -> Self {
        Self(swisseph::types::HouseSystem::Porphyry)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn PLACIDUS() -> Self {
        Self(swisseph::types::HouseSystem::Placidus)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn PULLEN_SR() -> Self {
        Self(swisseph::types::HouseSystem::PullenSR)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn REGIOMONTANUS() -> Self {
        Self(swisseph::types::HouseSystem::Regiomontanus)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn SRIPATI() -> Self {
        Self(swisseph::types::HouseSystem::Sripati)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn POLICH_PAGE() -> Self {
        Self(swisseph::types::HouseSystem::PolichPage)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn KRUSINSKI_PISA_GOELZER() -> Self {
        Self(swisseph::types::HouseSystem::KrusinskiPisaGoelzer)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn VEHLOW() -> Self {
        Self(swisseph::types::HouseSystem::Vehlow)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn WHOLE_SIGN() -> Self {
        Self(swisseph::types::HouseSystem::WholeSign)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn MERIDIAN() -> Self {
        Self(swisseph::types::HouseSystem::Meridian)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn APC() -> Self {
        Self(swisseph::types::HouseSystem::APC)
    }

    fn __repr__(&self) -> String {
        use swisseph::types::HouseSystem as H;
        let name = match self.0 {
            H::Equal => "EQUAL",
            H::Alcabitius => "ALCABITIUS",
            H::Campanus => "CAMPANUS",
            H::EqualMC => "EQUAL_MC",
            H::Carter => "CARTER",
            H::Gauquelin => "GAUQUELIN",
            H::Horizon => "HORIZON",
            H::Sunshine => "SUNSHINE",
            H::SunshineAlt => "SUNSHINE_ALT",
            H::SavardA => "SAVARD_A",
            H::Koch => "KOCH",
            H::PullenSD => "PULLEN_SD",
            H::Morinus => "MORINUS",
            H::EqualAries => "EQUAL_ARIES",
            H::Porphyry => "PORPHYRY",
            H::Placidus => "PLACIDUS",
            H::PullenSR => "PULLEN_SR",
            H::Regiomontanus => "REGIOMONTANUS",
            H::Sripati => "SRIPATI",
            H::PolichPage => "POLICH_PAGE",
            H::KrusinskiPisaGoelzer => "KRUSINSKI_PISA_GOELZER",
            H::Vehlow => "VEHLOW",
            H::WholeSign => "WHOLE_SIGN",
            H::Meridian => "MERIDIAN",
            H::APC => "APC",
        };
        format!("HouseSystem.{name}")
    }
}

// ---------------------------------------------------------------------------
// Enums without int representation
// ---------------------------------------------------------------------------

#[pyclass(frozen, eq, hash)]
#[derive(Clone, Copy, PartialEq, Eq, Hash)]
pub struct EphemerisSource(pub(crate) swisseph::types::EphemerisSource);

#[pymethods]
impl EphemerisSource {
    #[classattr]
    #[allow(non_snake_case)]
    fn JPL() -> Self {
        Self(swisseph::types::EphemerisSource::Jpl)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn SWISS() -> Self {
        Self(swisseph::types::EphemerisSource::Swiss)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn MOSHIER() -> Self {
        Self(swisseph::types::EphemerisSource::Moshier)
    }

    fn __repr__(&self) -> String {
        self.to_string()
    }
}

impl std::fmt::Display for EphemerisSource {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        use swisseph::types::EphemerisSource as E;
        let name = match self.0 {
            E::Jpl => "JPL",
            E::Swiss => "SWISS",
            E::Moshier => "MOSHIER",
            _ => "UNKNOWN",
        };
        write!(f, "EphemerisSource.{name}")
    }
}

#[pyclass(frozen, eq, hash)]
#[derive(Clone, Copy, PartialEq, Eq, Hash)]
pub struct FrameTransform(pub(crate) swisseph::types::FrameTransform);

#[pymethods]
impl FrameTransform {
    #[classattr]
    #[allow(non_snake_case)]
    fn J2000_TO_GCRS() -> Self {
        Self(swisseph::types::FrameTransform::J2000ToGcrs)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn GCRS_TO_J2000() -> Self {
        Self(swisseph::types::FrameTransform::GcrsToJ2000)
    }

    fn __repr__(&self) -> String {
        use swisseph::types::FrameTransform as F;
        let name = match self.0 {
            F::J2000ToGcrs => "J2000_TO_GCRS",
            F::GcrsToJ2000 => "GCRS_TO_J2000",
        };
        format!("FrameTransform.{name}")
    }
}

#[pyclass(frozen, eq, hash)]
#[derive(Clone, Copy, PartialEq, Eq, Hash)]
pub struct PrecessionDirection(pub(crate) swisseph::types::PrecessionDirection);

#[pymethods]
impl PrecessionDirection {
    #[classattr]
    #[allow(non_snake_case)]
    fn J2000_TO_DATE() -> Self {
        Self(swisseph::types::PrecessionDirection::J2000ToDate)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn DATE_TO_J2000() -> Self {
        Self(swisseph::types::PrecessionDirection::DateToJ2000)
    }

    fn __repr__(&self) -> String {
        use swisseph::types::PrecessionDirection as P;
        let name = match self.0 {
            P::J2000ToDate => "J2000_TO_DATE",
            P::DateToJ2000 => "DATE_TO_J2000",
        };
        format!("PrecessionDirection.{name}")
    }
}

// ---------------------------------------------------------------------------
// Body — complex enum with parameterized variants
// ---------------------------------------------------------------------------

#[pyclass(frozen, eq, hash)]
#[derive(Clone, Copy, PartialEq, Eq, Hash)]
pub struct Body(pub(crate) swisseph::types::Body);

#[pymethods]
impl Body {
    #[new]
    fn py_new(py: Python<'_>, raw_id: i32) -> PyResult<Self> {
        swisseph::types::Body::try_from(raw_id)
            .map(Self)
            .map_err(|e| crate::errors::to_pyerr(py, e))
    }

    #[staticmethod]
    fn asteroid(py: Python<'_>, mpc_number: i32) -> PyResult<Self> {
        swisseph::types::Body::asteroid(mpc_number)
            .map(Self)
            .map_err(|e| crate::errors::to_pyerr(py, e))
    }

    #[staticmethod]
    fn fictitious(py: Python<'_>, raw_id: i32) -> PyResult<Self> {
        swisseph::types::Body::fictitious(raw_id)
            .map(Self)
            .map_err(|e| crate::errors::to_pyerr(py, e))
    }

    #[staticmethod]
    fn planet_moon(py: Python<'_>, encoded: i32) -> PyResult<Self> {
        swisseph::types::Body::planet_moon(encoded)
            .map(Self)
            .map_err(|e| crate::errors::to_pyerr(py, e))
    }

    #[allow(clippy::wrong_self_convention)]
    fn to_raw_id(&self) -> i32 {
        self.0.to_raw_id()
    }

    fn __int__(&self) -> i32 {
        self.0.to_raw_id()
    }

    #[classattr]
    #[allow(non_snake_case)]
    fn SUN() -> Self {
        Self(swisseph::types::Body::Sun)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn MOON() -> Self {
        Self(swisseph::types::Body::Moon)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn MERCURY() -> Self {
        Self(swisseph::types::Body::Mercury)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn VENUS() -> Self {
        Self(swisseph::types::Body::Venus)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn MARS() -> Self {
        Self(swisseph::types::Body::Mars)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn JUPITER() -> Self {
        Self(swisseph::types::Body::Jupiter)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn SATURN() -> Self {
        Self(swisseph::types::Body::Saturn)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn URANUS() -> Self {
        Self(swisseph::types::Body::Uranus)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn NEPTUNE() -> Self {
        Self(swisseph::types::Body::Neptune)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn PLUTO() -> Self {
        Self(swisseph::types::Body::Pluto)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn MEAN_NODE() -> Self {
        Self(swisseph::types::Body::MeanNode)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn TRUE_NODE() -> Self {
        Self(swisseph::types::Body::TrueNode)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn MEAN_APOGEE() -> Self {
        Self(swisseph::types::Body::MeanApogee)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn OSCU_APOGEE() -> Self {
        Self(swisseph::types::Body::OscuApogee)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn EARTH() -> Self {
        Self(swisseph::types::Body::Earth)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn CHIRON() -> Self {
        Self(swisseph::types::Body::Chiron)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn PHOLUS() -> Self {
        Self(swisseph::types::Body::Pholus)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn CERES() -> Self {
        Self(swisseph::types::Body::Ceres)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn PALLAS() -> Self {
        Self(swisseph::types::Body::Pallas)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn JUNO() -> Self {
        Self(swisseph::types::Body::Juno)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn VESTA() -> Self {
        Self(swisseph::types::Body::Vesta)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn INTP_APOGEE() -> Self {
        Self(swisseph::types::Body::IntpApogee)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn INTP_PERIGEE() -> Self {
        Self(swisseph::types::Body::IntpPerigee)
    }
    #[classattr]
    #[allow(non_snake_case)]
    fn ECLIPTIC_NUTATION() -> Self {
        Self(swisseph::types::Body::EclipticNutation)
    }

    fn __repr__(&self) -> String {
        use swisseph::types::Body as B;
        match self.0 {
            B::Sun => "Body.SUN",
            B::Moon => "Body.MOON",
            B::Mercury => "Body.MERCURY",
            B::Venus => "Body.VENUS",
            B::Mars => "Body.MARS",
            B::Jupiter => "Body.JUPITER",
            B::Saturn => "Body.SATURN",
            B::Uranus => "Body.URANUS",
            B::Neptune => "Body.NEPTUNE",
            B::Pluto => "Body.PLUTO",
            B::MeanNode => "Body.MEAN_NODE",
            B::TrueNode => "Body.TRUE_NODE",
            B::MeanApogee => "Body.MEAN_APOGEE",
            B::OscuApogee => "Body.OSCU_APOGEE",
            B::Earth => "Body.EARTH",
            B::Chiron => "Body.CHIRON",
            B::Pholus => "Body.PHOLUS",
            B::Ceres => "Body.CERES",
            B::Pallas => "Body.PALLAS",
            B::Juno => "Body.JUNO",
            B::Vesta => "Body.VESTA",
            B::IntpApogee => "Body.INTP_APOGEE",
            B::IntpPerigee => "Body.INTP_PERIGEE",
            B::EclipticNutation => "Body.ECLIPTIC_NUTATION",
            B::Fictitious(id) => return format!("Body.fictitious({})", id.raw_id()),
            B::Asteroid(id) => return format!("Body.asteroid({})", id.mpc_number()),
            B::PlanetMoon(id) => return format!("Body.planet_moon({})", id.encoded()),
        }
        .into()
    }
}

// ---------------------------------------------------------------------------
// Small structs — frozen pyclasses
// ---------------------------------------------------------------------------

#[pyclass(frozen, get_all)]
#[derive(Clone)]
pub struct Epsilon {
    pub eps: f64,
    pub sin_eps: f64,
    pub cos_eps: f64,
}

#[pymethods]
impl Epsilon {
    #[new]
    fn py_new(eps_rad: f64) -> Self {
        let e = swisseph::types::Epsilon::new(eps_rad);
        Self {
            eps: e.eps,
            sin_eps: e.sin_eps,
            cos_eps: e.cos_eps,
        }
    }

    fn __repr__(&self) -> String {
        format!(
            "Epsilon(eps={}, sin_eps={}, cos_eps={})",
            self.eps, self.sin_eps, self.cos_eps
        )
    }
}

impl From<swisseph::types::Epsilon> for Epsilon {
    fn from(e: swisseph::types::Epsilon) -> Self {
        Self {
            eps: e.eps,
            sin_eps: e.sin_eps,
            cos_eps: e.cos_eps,
        }
    }
}

#[pyclass(frozen, get_all)]
#[derive(Clone)]
pub struct Nutation {
    pub dpsi: f64,
    pub deps: f64,
}

#[pymethods]
impl Nutation {
    #[new]
    #[pyo3(signature = (dpsi, deps))]
    fn py_new(dpsi: f64, deps: f64) -> Self {
        Self { dpsi, deps }
    }

    fn __repr__(&self) -> String {
        format!("Nutation(dpsi={}, deps={})", self.dpsi, self.deps)
    }
}

impl From<swisseph::types::Nutation> for Nutation {
    fn from(n: swisseph::types::Nutation) -> Self {
        Self {
            dpsi: n.dpsi,
            deps: n.deps,
        }
    }
}

#[pyclass(frozen, get_all)]
#[derive(Clone)]
pub struct DegreeParts {
    pub degrees: i32,
    pub minutes: i32,
    pub seconds: i32,
    pub second_fraction: f64,
    pub sign: i32,
}

#[pymethods]
impl DegreeParts {
    #[new]
    #[pyo3(signature = (degrees, minutes, seconds, second_fraction, sign))]
    fn py_new(degrees: i32, minutes: i32, seconds: i32, second_fraction: f64, sign: i32) -> Self {
        Self {
            degrees,
            minutes,
            seconds,
            second_fraction,
            sign,
        }
    }

    fn __repr__(&self) -> String {
        format!(
            "DegreeParts(degrees={}, minutes={}, seconds={}, second_fraction={}, sign={})",
            self.degrees, self.minutes, self.seconds, self.second_fraction, self.sign
        )
    }
}

impl From<swisseph::types::DegreeParts> for DegreeParts {
    fn from(d: swisseph::types::DegreeParts) -> Self {
        Self {
            degrees: d.degrees,
            minutes: d.minutes,
            seconds: d.seconds,
            second_fraction: d.second_fraction,
            sign: d.sign,
        }
    }
}

#[pyclass(frozen, get_all)]
#[derive(Clone)]
pub struct UtcComponents {
    pub year: i32,
    pub month: i32,
    pub day: i32,
    pub hour: i32,
    pub minute: i32,
    pub second: f64,
}

#[pymethods]
impl UtcComponents {
    #[new]
    #[pyo3(signature = (year, month, day, hour, minute, second))]
    fn py_new(year: i32, month: i32, day: i32, hour: i32, minute: i32, second: f64) -> Self {
        Self {
            year,
            month,
            day,
            hour,
            minute,
            second,
        }
    }

    fn __repr__(&self) -> String {
        format!(
            "UtcComponents(year={}, month={}, day={}, hour={}, minute={}, second={})",
            self.year, self.month, self.day, self.hour, self.minute, self.second
        )
    }
}

impl From<swisseph::types::UtcComponents> for UtcComponents {
    fn from(u: swisseph::types::UtcComponents) -> Self {
        Self {
            year: u.year,
            month: u.month,
            day: u.day,
            hour: u.hour,
            minute: u.minute,
            second: u.second,
        }
    }
}

impl From<&UtcComponents> for swisseph::types::UtcComponents {
    fn from(u: &UtcComponents) -> Self {
        Self {
            year: u.year,
            month: u.month,
            day: u.day,
            hour: u.hour,
            minute: u.minute,
            second: u.second,
        }
    }
}

#[pyclass(frozen, get_all)]
#[derive(Clone)]
pub struct FileData {
    pub path: String,
    pub start_jd: f64,
    pub end_jd: f64,
    pub denum: i32,
}

#[pymethods]
impl FileData {
    #[new]
    #[pyo3(signature = (path, start_jd, end_jd, denum))]
    fn py_new(path: String, start_jd: f64, end_jd: f64, denum: i32) -> Self {
        Self {
            path,
            start_jd,
            end_jd,
            denum,
        }
    }

    fn __repr__(&self) -> String {
        format!(
            "FileData(path='{}', start_jd={}, end_jd={}, denum={})",
            self.path, self.start_jd, self.end_jd, self.denum
        )
    }
}

impl From<swisseph::types::FileData> for FileData {
    fn from(f: swisseph::types::FileData) -> Self {
        Self {
            path: f.path.to_string_lossy().into_owned(),
            start_jd: f.start_jd,
            end_jd: f.end_jd,
            denum: f.denum,
        }
    }
}

#[pyclass(frozen, get_all)]
#[derive(Clone)]
pub struct UtcToJd {
    pub tt: f64,
    pub ut1: f64,
}

#[pymethods]
impl UtcToJd {
    #[new]
    #[pyo3(signature = (tt, ut1))]
    fn py_new(tt: f64, ut1: f64) -> Self {
        Self { tt, ut1 }
    }

    fn __repr__(&self) -> String {
        format!("UtcToJd(tt={}, ut1={})", self.tt, self.ut1)
    }
}

impl From<swisseph::types::UtcToJd> for UtcToJd {
    fn from(u: swisseph::types::UtcToJd) -> Self {
        Self {
            tt: u.tt.0,
            ut1: u.ut1.0,
        }
    }
}

// ---------------------------------------------------------------------------
// Module registration
// ---------------------------------------------------------------------------

pub fn register(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_class::<CalendarType>()?;
    m.add_class::<SiderealMode>()?;
    m.add_class::<FictitiousBody>()?;
    m.add_class::<FileDataKind>()?;
    m.add_class::<PrecessionModel>()?;
    m.add_class::<NutationModel>()?;
    m.add_class::<DeltaTModel>()?;
    m.add_class::<SiderealTimeModel>()?;
    m.add_class::<BiasModel>()?;
    m.add_class::<JplHorMode>()?;
    m.add_class::<JplHoraMode>()?;
    m.add_class::<HouseSystem>()?;
    m.add_class::<EphemerisSource>()?;
    m.add_class::<FrameTransform>()?;
    m.add_class::<PrecessionDirection>()?;
    m.add_class::<Body>()?;
    m.add_class::<Epsilon>()?;
    m.add_class::<Nutation>()?;
    m.add_class::<DegreeParts>()?;
    m.add_class::<UtcComponents>()?;
    m.add_class::<FileData>()?;
    m.add_class::<UtcToJd>()?;
    m.add_class::<RefracDir>()?;
    m.add_class::<AzAltDir>()?;
    m.add_class::<HorDir>()?;
    Ok(())
}
