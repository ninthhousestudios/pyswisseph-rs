# api-surface shard: Date/time free functions + Ephemeris time methods

Extracted from swisseph.rs.dart/docs/api-surface.md @ swisseph-rs rev 14a1df68
(= crates.io swisseph-rs 0.1.0). Generated shard — do not hand-edit; re-extract
from the monolith on crate upgrades. Implementing task: pyswisseph-rs/13.

> **KNOWN GAP**: the monolith excludes `sidereal_time` as a "pipeline
> internal", but the crate README documents `sidereal_time::sidereal_time`
> as the public `swe_sidtime` mapping. Task /13 must take the
> `sidereal_time` module signatures from the crate source (`docs.rs` or
> `../swisseph-rs/src/sidereal_time.rs`) and this shard should be updated
> when the monolith is re-extracted upstream.

## Free functions (→ various tasks)

### `src/date.rs`

```rust
pub const LEAP_SECONDS: [i32; 27] = [ /* packed YYYYMMDD dates, built-in IERS table */ ];

pub fn julday(year: i32, month: i32, day: i32, hour: f64, cal: CalendarType) -> f64;
// Port of swe_julday.

pub fn revjul(jd: f64, cal: CalendarType) -> (i32, i32, i32, f64); // (year, month, day, hour-UT)
// Port of swe_revjul.

pub fn date_conversion(year: i32, month: i32, day: i32, hour: f64, cal: CalendarType) -> crate::Result<f64>;
// Validates round-trip through julday/revjul (rejects e.g. Feb 30). Port of swe_date_conversion.

pub fn day_of_week(jd: f64) -> u8; // 0=Monday..6=Sunday. Port of swe_day_of_week.

pub fn utc_time_zone(input: &UtcComponents, tz_offset: f64) -> UtcComponents;
// Shifts UTC date/time by tz_offset (hours, east+), handling day rollover + leap-second flag.
// Port of swe_utc_time_zone.

pub fn utc_to_jd(
    utc: &UtcComponents, cal: CalendarType, leap_secs: &[i32], dt: &impl DeltaT,
) -> crate::Result<UtcToJd>;
// Port of swe_utc_to_jd. Pre-1972 input is treated as UT1 directly.

pub fn jdet_to_utc(
    jd_tt: JdTt, cal: CalendarType, leap_secs: &[i32], dt: &impl DeltaT,
) -> UtcComponents;
// Port of swe_jdet_to_utc.

pub fn jdut1_to_utc(
    jd_ut: JdUt1, cal: CalendarType, leap_secs: &[i32], dt: &impl DeltaT,
) -> UtcComponents;
// Port of swe_jdut1_to_utc.
```

### `Ephemeris` time-of-day / file-introspection / naming methods (`src/context.rs`)

```rust
#[doc(alias = "swe_time_equ")]
pub fn time_equ(&self, tjd_ut: f64) -> crate::Result<f64>;
// Equation of time E = LAT - LMT, in DAYS (positive = Sun ahead of mean).

#[doc(alias = "swe_lmt_to_lat")]
pub fn lmt_to_lat(&self, tjd_lmt: f64, geolon: f64) -> crate::Result<f64>;
// geolon degrees east-positive; both in/out are JD (UT-scale).

#[doc(alias = "swe_lat_to_lmt")]
pub fn lat_to_lmt(&self, tjd_lat: f64, geolon: f64) -> crate::Result<f64>;

#[doc(alias = "swe_get_current_file_data")]
pub fn file_data(&self, kind: FileDataKind, jd: f64) -> Option<FileData>;
// Stateless equivalent of swe_get_current_file_data(ifno): jd selects which file would
// serve that epoch. None for Moshier source, no covering file, or kind Asteroid/PlanetMoon.

pub fn file_data_for_body(&self, body: Body, jd: f64) -> Option<FileData>;
// Unlike file_data, handles individual asteroids/planet-moons by looking up that body's
// own .se1 file.

#[doc(alias = "swe_get_planet_name")]
pub fn get_planet_name(&self, body: Body) -> String;
// Resolves display name (built-in table for named bodies; file-header lookup + seasnam.txt
// override for numbered asteroids; fictitious catalog lookup for Body::Fictitious).
```


