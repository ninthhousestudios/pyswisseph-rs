# api-surface shard: Config

Extracted from swisseph.rs.dart/docs/api-surface.md @ swisseph-rs rev 14a1df68
(= crates.io swisseph-rs 0.1.0). Generated shard — do not hand-edit; re-extract
from the monolith on crate upgrades. Implementing task: pyswisseph-rs/7.

## Config (→ lib/src/types/config.dart, task /23)

`src/config.rs`.

```rust
pub struct TopoPosition {
    pub longitude: f64, // degrees, east-positive
    pub latitude: f64,  // degrees, north-positive
    pub altitude: f64,  // meters above sea level
}
// Derives: Debug, Clone, Copy (+ serde behind feature).

pub struct EphemerisConfig {
    pub ephemeris_source: EphemerisSource,      // default: Moshier
    pub ephe_path: Option<PathBuf>,             // required for Swiss/Jpl
    pub jpl_filename: Option<String>,           // default "de441.eph" when None
    pub sidereal_mode: Option<SiderealMode>,
    pub sidereal_t0: f64,                       // reference epoch (JD, TT unless sidereal_t0_is_ut)
    pub sidereal_ayan_t0: f64,                  // initial ayanamsa at sidereal_t0, degrees
    pub sidereal_bits: SiderealBits,
    pub sidereal_t0_is_ut: bool,
    pub topographic: Option<TopoPosition>,
    pub astro_models: AstroModels,
    pub tidal_acceleration: Option<f64>,        // None = auto-derive from ephemeris DE number
    pub delta_t_userdef: Option<f64>,           // days; bypasses all Delta T models when Some
    pub delta_t_table: Option<DeltaTTable>,     // 0.3.0; Ephemeris::new fills it from ephe_path when None
    // 0.4.0: extra_leap_seconds / leap_seconds_file removed (fixed table date::LEAP_SECONDS)
    pub asteroid_numbers: Vec<i32>,             // MPC numbers whose .se1 files to open
    pub planet_moon_numbers: Vec<i32>,          // raw ids 9401-9999 (or 9n99 COB) to open
}
// Derives: Debug, Clone (+ serde behind feature).
impl Default for EphemerisConfig { fn default() -> Self; } // see field defaults above

// 0.3.0 amendment (not in the monolith, which excludes core-only additions):
// src/deltat/table.rs — exposed in Python as swisseph_rs.config.DeltaTTable
// (not top-level: not a crate-root re-export).
pub struct DeltaTTable { /* values: Arc<[f64]> */ }
// Derives: Debug, Clone, PartialEq.
impl DeltaTTable {
    pub fn load(dir: &Path, base: &[f64]) -> Option<Self>;  // swe_deltat.txt, else sedeltat.txt; None if neither readable
    pub fn parse(contents: &[u8], base: &[f64]) -> Self;    // port of C init_dt over `base`
    // 0.4.0: `base` added. Python: base: Sequence[float] | None = None, where None is
    // swisseph::deltat::data::DT (the built-in SE3 table, what Ephemeris::new uses).
    pub fn values(&self) -> &[f64];           // seconds, index 0 = 1620
}

// impl block in ayanamsa.rs:
impl EphemerisConfig {
    pub fn set_sidereal_mode(&mut self, sid_mode: i32, t0: f64, ayan_t0: f64);
    // sid_mode bits 0-7 select a built-in ayanamsa index; remaining bits are SiderealBits
    // modifiers. sid_mode & 0xFF == 255 selects a caller-supplied (t0, ayan_t0) zero point.
    // Port of swe_set_sid_mode.
}
```

---


