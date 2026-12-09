# api-surface shard: Flags

Extracted from swisseph.rs.dart/docs/api-surface.md @ swisseph-rs rev 14a1df68
(= crates.io swisseph-rs 0.1.0). Generated shard — do not hand-edit; re-extract
from the monolith on crate upgrades. Implementing task: pyswisseph-rs/5.

## Flags (→ lib/src/types/flags.dart, task /23)

All in `src/flags.rs`, built with the `bitflags!` macro (`u32` storage,
`Debug, Clone, Copy, PartialEq, Eq, Hash` + serde behind feature).

```rust
pub struct CalcFlags: u32 {
    const JPLEPH        = 1;
    const SWIEPH        = 2;
    const MOSEPH        = 4;
    const HELCTR        = 8;        // forces NOABERR | NOGDEFL
    const TRUEPOS       = 16;
    const J2000         = 32;
    const NONUT         = 64;
    const SPEED3        = 128;      // auto-set when SPEED+TOPOCTR+!NOABERR
    const SPEED         = 256;
    const NOGDEFL       = 512;
    const NOABERR       = 1024;
    const EQUATORIAL    = 2048;
    const XYZ           = 4096;
    const RADIANS       = 8192;
    const BARYCTR       = 16384;    // forces NOABERR | NOGDEFL; Swiss/JPL only
    const TOPOCTR       = 32768;    // bit-aliased as SEFLG_ORBEL_AA in orbital-element context
    const SIDEREAL      = 65536;
    const ICRS          = 131072;
    const DPSIDEPS_1980 = 262144;   // C: SEFLG_JPLHOR
    const JPLHOR_APPROX = 524288;
    const CENTER_BODY   = 1048576;
    // combos:
    const ASTROMETRIC   = Self::NOABERR.bits() | Self::NOGDEFL.bits();
    const DEFAULTEPH    = Self::SWIEPH.bits();
}

pub struct SiderealBits: u32 {
    const ECL_T0         = 256;
    const SSY_PLANE      = 512;
    const USER_UT        = 1024;
    const ECL_DATE       = 2048;
    const NO_PREC_OFFSET = 4096;
    const PREC_ORIG      = 8192;
}

/// NOTE: appears unused/dead in the crate — the actually-exported
/// method-selector type for Ephemeris::nod_aps is `nodaps::NodApsMethod`
/// (an independently-declared bitflags struct with an identical bit layout:
/// MEAN=1, OSCU=2, OSCU_BAR=4, FOPOINT=256). NodeBits is `pub` inside `pub mod
/// flags` but is never re-exported from lib.rs and never referenced anywhere
/// else in the crate. Prefer `NodApsMethod` for the Dart transliteration.
pub struct NodeBits: u32 {
    const MEAN     = 1;
    const OSCU     = 2;
    const OSCU_BAR = 4;
    const FOPOINT  = 256;
}

pub struct EclipseFlags: u32 {
    const CENTRAL           = 1;
    const NONCENTRAL        = 2;
    const TOTAL             = 4;
    const ANNULAR           = 8;
    const PARTIAL           = 16;
    const HYBRID            = 32;    // C: SE_ECL_ANNULAR_TOTAL
    const PENUMBRAL         = 64;
    const VISIBLE           = 128;
    const MAX_VISIBLE       = 256;
    const PARTBEG_VISIBLE   = 512;
    const TOTBEG_VISIBLE    = 1024;
    const TOTEND_VISIBLE    = 2048;
    const PARTEND_VISIBLE   = 4096;
    const PENUMBBEG_VISIBLE = 8192;
    const PENUMBEND_VISIBLE = 16384;
    // Same bits, different meaning by call-site context (lunar-eclipse vs. occultation):
    const OCC_BEG_DAYLIGHT  = 8192;   // == PENUMBBEG_VISIBLE
    const OCC_END_DAYLIGHT  = 16384;  // == PENUMBEND_VISIBLE
    const ONE_TRY           = 32768;
    // masks:
    const ALLTYPES_SOLAR = CENTRAL|NONCENTRAL|TOTAL|ANNULAR|PARTIAL|HYBRID;
    const ALLTYPES_LUNAR = TOTAL|PARTIAL|PENUMBRAL;
}

pub struct RiseSetFlags: u32 {
    const RISE              = 1;
    const SET               = 2;
    const MTRANSIT          = 4;
    const ITRANSIT          = 8;
    const GEOCTR_NO_ECL_LAT = 128;
    const DISC_CENTER       = 256;
    const NO_REFRACTION     = 512;
    const CIVIL_TWILIGHT    = 1024;
    const NAUTIC_TWILIGHT   = 2048;
    const ASTRO_TWILIGHT    = 4096;
    const DISC_BOTTOM       = 8192;
    const FIXED_DISC_SIZE   = 16384;
    const FORCE_SLOW        = 32768;
    // combo:
    const HINDU_RISING = DISC_CENTER | NO_REFRACTION | GEOCTR_NO_ECL_LAT;
    const ASTROLOGICAL_RISING = DISC_CENTER | NO_REFRACTION;  // 0.4.0 (SE3)
}

pub struct SplitDegFlags: u32 {
    const ROUND_SEC  = 1;
    const ROUND_MIN  = 2;
    const ROUND_DEG  = 4;
    const ZODIACAL   = 8;
    const KEEP_SIGN  = 16;
    const KEEP_DEG   = 32;
    const NAKSHATRA  = 1024;
}

pub struct HeliacalFlags: u32 {
    const LONG_SEARCH     = 128;
    const HIGH_PRECISION  = 256;
    const OPTICAL_PARAMS  = 512;
    const NO_DETAILS      = 1024;
    const SEARCH_1_PERIOD = 2048;
    const VISLIM_DARK     = 4096;
    const VISLIM_NOMOON   = 8192;
    const VISLIM_PHOTOPIC = 16384;
    const VISLIM_SCOTOPIC = 32768;
    const AV              = 65536;    // also == AVKIND_VR
    const AVKIND_VR       = 65536;
    const AVKIND_PTO      = 131072;
    const AVKIND_MIN7     = 262144;
    const AVKIND_MIN9     = 524288;
    // mask:
    const AVKIND = AVKIND_VR | AVKIND_PTO | AVKIND_MIN7 | AVKIND_MIN9;
}

pub struct VisLimFlags: u32 {
    const SCOTOPIC = 1;
    const MIXED    = 2;
}
```

`NodApsMethod` (declared in `src/nodaps.rs`, re-exported from crate root) is
the true method-selector for `nod_aps`/`nod_aps_ut` — see the Ephemeris
phenomena/orbital section below.

---


