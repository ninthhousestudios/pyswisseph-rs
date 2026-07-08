# api-surface shard: Eclipses and occultations

Extracted from swisseph.rs.dart/docs/api-surface.md @ swisseph-rs rev 14a1df68
(= crates.io swisseph-rs 0.1.0). Generated shard — do not hand-edit; re-extract
from the monolith on crate upgrades. Implementing task: pyswisseph-rs/16.

## Ephemeris — eclipses & occultations (→ task /30)

All in `src/context.rs` `impl Ephemeris`, delegating to `pub(crate)` functions
in `src/eclipse.rs` (eclipse.rs itself has **no publicly-reachable free
functions or struct impls** — every entry point is an `Ephemeris` method).

```rust
#[doc(alias = "swe_sol_eclipse_where")]
pub fn sol_eclipse_where(&self, tjd_ut: f64, ifl: CalcFlags) -> Result<EclipseWhere, Error>;

pub fn eclipse_how_at(
    &self, tjd_ut: f64, ipl: Body, starname: Option<&str>, ifl: CalcFlags, geopos: [f64; 3],
) -> Result<EclipseHow, Error>;
// Raw local eclipse/occultation circumstances: no CENTRAL/NONCENTRAL merge, no
// redundant az/alt recompute, no horizon-visibility gate (bare internal eclipse_how).

#[doc(alias = "swe_sol_eclipse_how")]
pub fn sol_eclipse_how(&self, tjd_ut: f64, ifl: CalcFlags, geopos: [f64; 3]) -> Result<EclipseHow, Error>;

#[doc(alias = "swe_sol_eclipse_when_glob")]
pub fn sol_eclipse_when_glob(
    &self, tjd_start: f64, ifl: CalcFlags, ifltype: EclipseFlags, backward: bool,
) -> Result<SolarEclipseGlobal, Error>;

#[doc(alias = "swe_sol_eclipse_when_loc")]
pub fn sol_eclipse_when_loc(
    &self, tjd_start: f64, ifl: CalcFlags, geopos: [f64; 3], backward: bool,
) -> Result<SolarEclipseLocal, Error>;

#[doc(alias = "swe_lun_eclipse_how")]
pub fn lun_eclipse_how(&self, tjd_ut: f64, ifl: CalcFlags, geopos: [f64; 3]) -> Result<LunarEclipseHow, Error>;

#[doc(alias = "swe_lun_eclipse_when")]
pub fn lun_eclipse_when(
    &self, tjd_start: f64, ifl: CalcFlags, ifltype: EclipseFlags, backward: bool,
) -> Result<LunarEclipseGlobal, Error>;

#[doc(alias = "swe_lun_eclipse_when_loc")]
pub fn lun_eclipse_when_loc(
    &self, tjd_start: f64, ifl: CalcFlags, geopos: [f64; 3], backward: bool,
) -> Result<LunarEclipseLocal, Error>;

#[doc(alias = "swe_lun_occult_where")]
pub fn lun_occult_where(
    &self, tjd_ut: f64, body: Body, starname: Option<&str>, ifl: CalcFlags,
) -> Result<EclipseWhere, Error>;
// starname (non-empty) takes precedence over body.

#[doc(alias = "swe_lun_occult_when_glob")]
pub fn lun_occult_when_glob(
    &self, tjd_start: f64, body: Body, starname: Option<&str>, ifl: CalcFlags,
    ifltype: EclipseFlags, backward: bool,
) -> Result<OccultGlobal, Error>;

#[doc(alias = "swe_lun_occult_when_loc")]
pub fn lun_occult_when_loc(
    &self, tjd_start: f64, body: Body, starname: Option<&str>, ifl: CalcFlags,
    geopos: [f64; 3], backward: bool,
) -> Result<OccultLocal, Error>;

#[doc(alias = "swe_gauquelin_sector")]
pub fn gauquelin_sector_geometric(
    &self, t_ut: f64, body: Body, starname: Option<&str>, imeth: i32, flags: CalcFlags,
    geolon: f64, geolat: f64,
) -> Result<f64, Error>;
// imeth 0 = with ecliptic latitude, 1 = without. Sector 1.0-36.0.

#[doc(alias = "swe_gauquelin_sector")]
pub fn gauquelin_sector(
    &self, t_ut: f64, body: Body, starname: Option<&str>, flags: CalcFlags, imeth: i32,
    geopos: [f64; 3], atpress: f64, attemp: f64,
) -> Result<f64, Error>;
// Full dispatcher: imeth 0/1 -> geometric; imeth 2-5 -> rise/set-based method.
```

### Result types (`src/eclipse.rs`, all `#[derive(Debug, Clone, Copy)]` + serde behind feature; no impl blocks)

```rust
pub struct EclipseWhere {
    pub central_longitude: f64,
    pub central_latitude: f64,
    pub core_diameter_km: f64,             // signed: + annular, - or 0 total
    pub penumbra_diameter_km: f64,
    pub shadow_axis_distance_km: f64,
    pub umbra_diameter_fundamental_km: f64,
    pub penumbra_diameter_fundamental_km: f64,
    pub cos_umbra_half_angle: f64,
    pub cos_penumbra_half_angle: f64,
    pub flags: EclipseFlags,               // empty = no eclipse anywhere on Earth
}

pub struct EclipseHow {
    pub magnitude: f64,           // IMCCE convention
    pub diameter_ratio: f64,
    pub obscuration: f64,
    pub core_diameter_km: f64,    // 0.0 unless caller fills from EclipseWhere
    pub azimuth: f64,             // from south, clockwise via west
    pub true_altitude: f64,
    pub apparent_altitude: f64,
    pub elongation: f64,
    pub nasa_magnitude: f64,
    pub saros_series: f64,       // -99999999.0 if none found (Sun eclipses only)
    pub saros_member: f64,       // 1-based
    pub flags: EclipseFlags,
}

pub struct SolarEclipseGlobal {
    pub time_maximum: f64,
    pub time_ra_conjunction: f64,     // or 0.0
    pub time_begin: f64,
    pub time_end: f64,
    pub time_totality_begin: f64,     // 0.0 if partial
    pub time_totality_end: f64,
    pub time_centerline_begin: f64,   // 0.0 if noncentral
    pub time_centerline_end: f64,
    pub flags: EclipseFlags,          // never empty
}

pub struct SolarEclipseLocal {
    pub time_maximum: f64,
    pub time_first_contact: f64,
    pub time_second_contact: f64,  // 0.0 if only partial
    pub time_third_contact: f64,   // 0.0 if only partial
    pub time_fourth_contact: f64,
    pub time_sunrise: f64,         // 0.0 if none
    pub time_sunset: f64,          // 0.0 if none
    pub attr: EclipseHow,
    pub flags: EclipseFlags,       // never empty
}

pub struct LunarEclipseHow {
    pub umbral_magnitude: f64,
    pub penumbral_magnitude: f64,
    pub azimuth: f64,
    pub true_altitude: f64,
    pub apparent_altitude: f64,
    pub distance_from_opposition: f64,
    pub saros_series: f64,      // -99999999.0 if none found
    pub saros_member: f64,      // 1-based
    pub flags: EclipseFlags,    // empty, or exactly one of TOTAL/PARTIAL/PENUMBRAL
}

pub struct LunarEclipseGlobal {
    pub time_maximum: f64,
    pub time_partial_begin: f64,    // 0.0 if only penumbral
    pub time_partial_end: f64,
    pub time_totality_begin: f64,   // 0.0 unless total
    pub time_totality_end: f64,
    pub time_penumbral_begin: f64,  // always set
    pub time_penumbral_end: f64,    // always set
    pub flags: EclipseFlags,        // exactly one of TOTAL/PARTIAL/PENUMBRAL
}

pub struct LunarEclipseLocal {
    pub time_maximum: f64,
    pub time_partial_begin: f64,
    pub time_partial_end: f64,
    pub time_totality_begin: f64,
    pub time_totality_end: f64,
    pub time_penumbral_begin: f64,
    pub time_penumbral_end: f64,
    pub time_moonrise: f64,   // 0.0 if none
    pub time_moonset: f64,    // 0.0 if none
    pub attr: LunarEclipseHow,
    pub flags: EclipseFlags,
}

pub struct OccultGlobal {
    pub time_maximum: f64,
    pub time_ra_conjunction: f64,   // transit instant of the occulted body
    pub time_begin: f64,
    pub time_end: f64,
    pub time_totality_begin: f64,
    pub time_totality_end: f64,
    pub time_centerline_begin: f64,
    pub time_centerline_end: f64,
    pub flags: EclipseFlags,        // ANNULAR/HYBRID only possible when ipl == Body::Sun
}

pub struct OccultLocal {
    pub time_maximum: f64,
    pub time_first_contact: f64,    // aliased from time_second_contact for a star
    pub time_second_contact: f64,
    pub time_third_contact: f64,
    pub time_fourth_contact: f64,   // aliased from time_third_contact for a star
    pub time_rise: f64,             // 0.0 unless occulted body rises within [1st,4th] window
    pub time_set: f64,              // 0.0 unless it sets within that window
    pub attr: EclipseHow,
    pub flags: EclipseFlags,        // + OCC_BEG_DAYLIGHT / OCC_END_DAYLIGHT
}
```

---


