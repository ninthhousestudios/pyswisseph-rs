# api-surface shard: Crossings

Extracted from swisseph.rs.dart/docs/api-surface.md @ swisseph-rs rev 14a1df68
(= crates.io swisseph-rs 0.1.0). Generated shard — do not hand-edit; re-extract
from the monolith on crate upgrades. Implementing task: pyswisseph-rs/18.

## Ephemeris — crossings (→ task /32)

```rust
#[doc(alias = "swe_solcross")]
pub fn solcross(&self, x2cross: f64, jd_et: f64, flags: CalcFlags) -> Result<f64, Error>;
#[doc(alias = "swe_solcross_ut")]
pub fn solcross_ut(&self, x2cross: f64, jd_ut: f64, flags: CalcFlags) -> Result<f64, Error>;
#[doc(alias = "swe_mooncross")]
pub fn mooncross(&self, x2cross: f64, jd_et: f64, flags: CalcFlags) -> Result<f64, Error>;
#[doc(alias = "swe_mooncross_ut")]
pub fn mooncross_ut(&self, x2cross: f64, jd_ut: f64, flags: CalcFlags) -> Result<f64, Error>;
#[doc(alias = "swe_mooncross_node")]
pub fn mooncross_node(&self, jd_et: f64, flags: CalcFlags) -> Result<MoonCrossing, Error>;
#[doc(alias = "swe_mooncross_node_ut")]
pub fn mooncross_node_ut(&self, jd_ut: f64, flags: CalcFlags) -> Result<MoonCrossing, Error>;
#[doc(alias = "swe_helio_cross")]
pub fn helio_cross(&self, body: Body, x2cross: f64, jd_et: f64, flags: CalcFlags, dir: i32) -> Result<f64, Error>;
// dir >= 0 forward, dir < 0 backward.
#[doc(alias = "swe_helio_cross_ut")]
pub fn helio_cross_ut(&self, body: Body, x2cross: f64, jd_ut: f64, flags: CalcFlags, dir: i32) -> Result<f64, Error>;
```

### `MoonCrossing` (`src/crossings.rs`)

```rust
#[derive(Clone, Copy)]
pub struct MoonCrossing {
    pub jd: f64,         // same time scale as the search (TT or UT)
    pub longitude: f64,  // Moon's ecliptic longitude at crossing, degrees
    pub latitude: f64,   // Moon's ecliptic latitude at crossing, degrees (~0 by construction)
}
```

### Free functions in `src/crossings.rs` (module-level; these are what the `Ephemeris` methods above delegate to — listed for completeness, same signatures modulo the leading `eph: &Ephemeris` parameter)

```rust
pub fn solcross(eph: &Ephemeris, x2cross: f64, jd_et: f64, flags: CalcFlags) -> Result<f64, Error>;
pub fn solcross_ut(eph: &Ephemeris, x2cross: f64, jd_ut: f64, flags: CalcFlags) -> Result<f64, Error>;
pub fn mooncross(eph: &Ephemeris, x2cross: f64, jd_et: f64, flags: CalcFlags) -> Result<f64, Error>;
pub fn mooncross_ut(eph: &Ephemeris, x2cross: f64, jd_ut: f64, flags: CalcFlags) -> Result<f64, Error>;
pub fn mooncross_node(eph: &Ephemeris, jd_et: f64, flags: CalcFlags) -> Result<MoonCrossing, Error>;
pub fn mooncross_node_ut(eph: &Ephemeris, jd_ut: f64, flags: CalcFlags) -> Result<MoonCrossing, Error>;
pub fn helio_cross(eph: &Ephemeris, body: Body, x2cross: f64, jd_et: f64, flags: CalcFlags, dir: i32) -> Result<f64, Error>;
pub fn helio_cross_ut(eph: &Ephemeris, body: Body, x2cross: f64, jd_ut: f64, flags: CalcFlags, dir: i32) -> Result<f64, Error>;
```

---


