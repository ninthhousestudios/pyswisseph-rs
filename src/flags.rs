// SPDX-License-Identifier: AGPL-3.0-or-later
// Copyright (C) 2026 Ninth House Studios

use pyo3::prelude::*;

macro_rules! bitflag_pyclass {
    (
        $name:ident {
            $($const_name:ident = $value:expr),* $(,)?
        }
    ) => {
        #[pyclass(frozen, eq, hash)]
        #[derive(Clone, Copy, PartialEq, Eq, Hash)]
        pub struct $name(pub(crate) u32);

        #[pymethods]
        impl $name {
            #[new]
            fn py_new(value: u32) -> Self {
                Self(value)
            }

            $(
                #[classattr]
                #[allow(non_snake_case)]
                fn $const_name() -> Self {
                    Self($value)
                }
            )*

            fn __or__(&self, other: &Self) -> Self { Self(self.0 | other.0) }
            fn __and__(&self, other: &Self) -> Self { Self(self.0 & other.0) }
            fn __xor__(&self, other: &Self) -> Self { Self(self.0 ^ other.0) }
            fn __invert__(&self) -> Self { Self(!self.0) }
            fn __int__(&self) -> u32 { self.0 }
            fn __bool__(&self) -> bool { self.0 != 0 }
            fn __contains__(&self, item: &Self) -> bool { (self.0 & item.0) == item.0 }

            fn __repr__(&self) -> String { self.to_string() }
        }

        impl std::fmt::Display for $name {
            fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
                write!(f, "{}(0x{:x})", stringify!($name), self.0)
            }
        }
    };
}

bitflag_pyclass!(CalcFlags {
    JPLEPH        = 1,
    SWIEPH        = 2,
    MOSEPH        = 4,
    HELCTR        = 8,
    TRUEPOS       = 16,
    J2000         = 32,
    NONUT         = 64,
    SPEED3        = 128,
    SPEED         = 256,
    NOGDEFL       = 512,
    NOABERR       = 1024,
    EQUATORIAL    = 2048,
    XYZ           = 4096,
    RADIANS       = 8192,
    BARYCTR       = 16384,
    TOPOCTR       = 32768,
    SIDEREAL      = 65536,
    ICRS          = 131072,
    DPSIDEPS_1980 = 262144,
    JPLHOR_APPROX = 524288,
    CENTER_BODY   = 1048576,
    ASTROMETRIC   = 1536,
    DEFAULTEPH    = 2,
});

bitflag_pyclass!(SiderealBits {
    ECL_T0         = 256,
    SSY_PLANE      = 512,
    USER_UT        = 1024,
    ECL_DATE       = 2048,
    NO_PREC_OFFSET = 4096,
    PREC_ORIG      = 8192,
});

bitflag_pyclass!(NodApsMethod {
    MEAN     = 1,
    OSCU     = 2,
    OSCU_BAR = 4,
    FOPOINT  = 256,
});

bitflag_pyclass!(EclipseFlags {
    CENTRAL           = 1,
    NONCENTRAL        = 2,
    TOTAL             = 4,
    ANNULAR           = 8,
    PARTIAL           = 16,
    HYBRID            = 32,
    PENUMBRAL         = 64,
    VISIBLE           = 128,
    MAX_VISIBLE       = 256,
    PARTBEG_VISIBLE   = 512,
    TOTBEG_VISIBLE    = 1024,
    TOTEND_VISIBLE    = 2048,
    PARTEND_VISIBLE   = 4096,
    PENUMBBEG_VISIBLE = 8192,
    PENUMBEND_VISIBLE = 16384,
    OCC_BEG_DAYLIGHT  = 8192,
    OCC_END_DAYLIGHT  = 16384,
    ONE_TRY           = 32768,
    ALLTYPES_SOLAR    = 63,
    ALLTYPES_LUNAR    = 84,
});

bitflag_pyclass!(RiseSetFlags {
    RISE              = 1,
    SET               = 2,
    MTRANSIT          = 4,
    ITRANSIT          = 8,
    GEOCTR_NO_ECL_LAT = 128,
    DISC_CENTER       = 256,
    NO_REFRACTION     = 512,
    CIVIL_TWILIGHT    = 1024,
    NAUTIC_TWILIGHT   = 2048,
    ASTRO_TWILIGHT    = 4096,
    DISC_BOTTOM       = 8192,
    FIXED_DISC_SIZE   = 16384,
    FORCE_SLOW        = 32768,
    HINDU_RISING      = 896,
    ASTROLOGICAL_RISING = 768,
});

bitflag_pyclass!(SplitDegFlags {
    ROUND_SEC = 1,
    ROUND_MIN = 2,
    ROUND_DEG = 4,
    ZODIACAL  = 8,
    KEEP_SIGN = 16,
    KEEP_DEG  = 32,
    NAKSHATRA = 1024,
});

bitflag_pyclass!(HeliacalFlags {
    LONG_SEARCH     = 128,
    HIGH_PRECISION  = 256,
    OPTICAL_PARAMS  = 512,
    NO_DETAILS      = 1024,
    SEARCH_1_PERIOD = 2048,
    VISLIM_DARK     = 4096,
    VISLIM_NOMOON   = 8192,
    VISLIM_PHOTOPIC = 16384,
    VISLIM_SCOTOPIC = 32768,
    AV              = 65536,
    AVKIND_VR       = 65536,
    AVKIND_PTO      = 131072,
    AVKIND_MIN7     = 262144,
    AVKIND_MIN9     = 524288,
    AVKIND          = 983040,
});

bitflag_pyclass!(VisLimFlags {
    SCOTOPIC = 1,
    MIXED    = 2,
});

pub fn register(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_class::<CalcFlags>()?;
    m.add_class::<SiderealBits>()?;
    m.add_class::<NodApsMethod>()?;
    m.add_class::<EclipseFlags>()?;
    m.add_class::<RiseSetFlags>()?;
    m.add_class::<SplitDegFlags>()?;
    m.add_class::<HeliacalFlags>()?;
    m.add_class::<VisLimFlags>()?;
    Ok(())
}
