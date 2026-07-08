# api-surface shard: Phenomena, nodes/apsides, orbital

Extracted from swisseph.rs.dart/docs/api-surface.md @ swisseph-rs rev 14a1df68
(= crates.io swisseph-rs 0.1.0). Generated shard — do not hand-edit; re-extract
from the monolith on crate upgrades. Implementing task: pyswisseph-rs/19.

## Ephemeris — phenomena & orbital (→ task /33)

```rust
#[doc(alias = "swe_pheno")]
pub fn pheno(&self, tjd_et: f64, body: Body, flags: CalcFlags) -> Result<(Phenomena, CalcFlags), Error>;

pub fn pheno_with_config(
    &self, tjd_et: f64, body: Body, flags: CalcFlags, config: &EphemerisConfig,
) -> Result<(Phenomena, CalcFlags), Error>;

#[doc(alias = "swe_pheno_ut")]
pub fn pheno_ut(&self, tjd_ut: f64, body: Body, flags: CalcFlags) -> Result<(Phenomena, CalcFlags), Error>;

pub fn pheno_ut_with_config(
    &self, tjd_ut: f64, body: Body, flags: CalcFlags, config: &EphemerisConfig,
) -> Result<(Phenomena, CalcFlags), Error>;

#[doc(alias = "swe_nod_aps")]
pub fn nod_aps(
    &self, tjd_et: f64, body: Body, flags: CalcFlags, method: NodApsMethod,
) -> Result<NodesApsides, Error>;

#[doc(alias = "swe_nod_aps_ut")]
pub fn nod_aps_ut(
    &self, tjd_ut: f64, body: Body, flags: CalcFlags, method: NodApsMethod,
) -> Result<NodesApsides, Error>;

#[doc(alias = "swe_get_orbital_elements")]
pub fn get_orbital_elements(&self, tjd_et: f64, body: Body, flags: CalcFlags) -> Result<OrbitalElements, Error>;
// Rejects Sun, lunar nodes, apsides. Note: TOPOCTR flag is bit-aliased as ORBEL_AA here
// (sum masses inside the orbit), not a topocentric request.

#[doc(alias = "swe_orbit_max_min_true_distance")]
pub fn orbit_max_min_true_distance(
    &self, tjd_et: f64, body: Body, flags: CalcFlags,
) -> Result<(f64, f64, f64), Error>; // (dmax, dmin, dtrue), AU
```

### `Phenomena` (`src/phenomena.rs`)

```rust
#[derive(Debug, Clone, Copy)]
pub struct Phenomena {
    pub phase_angle: f64,           // Sun-planet-Earth angle, degrees
    pub phase: f64,                 // illuminated fraction, 0..1
    pub elongation: f64,            // Sun-Earth-planet angle, degrees
    pub apparent_diameter: f64,     // degrees
    pub apparent_magnitude: f64,
    pub horizontal_parallax: f64,   // Moon only, degrees; 0 for all other bodies
}
```
Free functions (module-level, delegate targets of the Ephemeris methods above):
```rust
pub fn pheno(eph: &Ephemeris, tjd_et: f64, body: Body, flags: CalcFlags) -> Result<(Phenomena, CalcFlags), Error>;
pub fn pheno_ut(eph: &Ephemeris, tjd_ut: f64, body: Body, flags: CalcFlags) -> Result<(Phenomena, CalcFlags), Error>;
```
(`pheno_with_config`/`pheno_ut_with_config` module-level fns are `pub(crate)`.)

### `NodApsMethod` / `NodesApsides` (`src/nodaps.rs`)

```rust
pub struct NodApsMethod: u32 {  // bitflags; mirrors C's SE_NODBIT_*
    const MEAN     = 1;  // mean orbital elements (also the behavior when empty)
    const OSCU     = 2;  // osculating about the Sun (geocentric for the Moon)
    const OSCU_BAR = 4;  // osculating about the barycenter (bodies beyond ~6 AU only)
    const FOPOINT  = 256; // return the ellipse's 2nd focal point instead of aphelion
}

pub struct NodesApsides {
    pub ascending: [f64; 6],
    pub descending: [f64; 6],
    pub perihelion: [f64; 6],
    pub aphelion: [f64; 6], // or the 2nd focal point if FOPOINT requested
}
```
No free public functions or struct impls beyond the bitflags-generated API
(`nod_aps`/`transform_nodaps_output` are `pub(crate)`).

### `OrbitalElements` (`src/orbit.rs`)

```rust
#[derive(Debug, Clone, Copy)]
pub struct OrbitalElements {
    pub semi_major_axis: f64,      // AU
    pub eccentricity: f64,
    pub inclination: f64,          // deg
    pub ascending_node: f64,       // Ω, deg
    pub arg_perihelion: f64,       // ω, deg
    pub perihelion_lon: f64,       // ϖ = Ω+ω, deg
    pub mean_anomaly: f64,         // M₀, deg
    pub true_anomaly: f64,         // deg
    pub eccentric_anomaly: f64,    // deg
    pub mean_longitude: f64,       // deg
    pub sidereal_period: f64,      // tropical years, J2000
    pub mean_daily_motion: f64,    // deg/day
    pub tropical_period: f64,      // years
    pub synodic_period: f64,       // days; negative for inner planets/Moon
    pub perihelion_passage: f64,   // JD, TT
    pub perihelion_distance: f64,  // AU
    pub aphelion_distance: f64,    // AU
}
impl OrbitalElements {
    pub fn as_array(&self) -> [f64; 17]; // dret-ordered flat array
}
```
No free public module-level functions (`get_orbital_elements`,
`orbit_max_min_true_distance` are `pub(crate)`).

---


