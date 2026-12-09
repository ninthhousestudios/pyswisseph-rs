# api-surface shard: Ephemeris houses

Extracted from swisseph.rs.dart/docs/api-surface.md @ swisseph-rs rev 14a1df68
(= crates.io swisseph-rs 0.1.0). Generated shard — do not hand-edit; re-extract
from the monolith on crate upgrades. Implementing task: pyswisseph-rs/11.

## Ephemeris — houses (→ task /28)

```rust
#[doc(alias = "swe_houses")]
pub fn houses(
    &self, tjd_ut: f64, geolat: f64, geolon: f64, hsys: HouseSystem,
) -> Result<HouseResult, Error>;
// == houses_ex2(tjd_ut, CalcFlags::empty(), geolat, geolon, hsys)

#[doc(alias = "swe_houses_ex")]
pub fn houses_ex(
    &self, tjd_ut: f64, flags: CalcFlags, geolat: f64, geolon: f64, hsys: HouseSystem,
) -> Result<HouseResult, Error>;
// == houses_ex2(...) (speeds always included)

#[doc(alias = "swe_houses_ex2")]
pub fn houses_ex2(
    &self, tjd_ut: f64, flags: CalcFlags, geolat: f64, geolon: f64, hsys: HouseSystem,
) -> Result<HouseResult, Error>;
// Supports SIDEREAL, NONUT, RADIANS flags.

pub fn get_orbital_elements(&self, tjd_et: f64, body: Body, flags: CalcFlags) -> Result<OrbitalElements, Error>;
// (listed here for cross-reference; see Ephemeris — phenomena & orbital below)
```

### `HouseResult` / `AscMc` (`src/houses.rs`)

```rust
pub struct AscMc {
    pub ascendant: f64,
    pub mc: f64,
    pub armc: f64,
    pub vertex: f64,
    pub equatorial_ascendant: f64,
    pub coascendant_koch: f64,
    pub coascendant_munkasey: f64,
    pub polar_ascendant: f64,
}
impl AscMc {
    pub fn as_array(&self) -> [f64; 8]; // same order as C's ascmc[]
}

pub struct HouseResult {
    pub cusps: [f64; 37],       // index 0 unused, 1..=36 populated per house system
    pub cusp_speeds: [f64; 37], // degrees/day, same indexing
    pub ascmc: AscMc,
    pub ascmc_speeds: AscMc,    // degrees/day
}
```
Both derive `Debug, Clone[, Copy for AscMc]` (+ serde behind feature).

### Free functions in `src/houses.rs` (not `Ephemeris` methods)

```rust
pub fn houses_armc(
    armc: f64, geolat: f64, eps: f64, hsys: HouseSystem, sundec: Option<f64>,
) -> Result<HouseResult, Error>;
// Port of swe_houses_armc_ex2: cusps + angular points + their ARMC-finite-difference speeds.

pub fn sidereal_houses_trad(
    armc: f64, geolat: f64, eps: f64, hsys: HouseSystem, sundec: Option<f64>, ayanamsa: f64,
    ayanamsa_rate: f64,
) -> Result<HouseResult, Error>;
// Tropical houses via houses_armc, then every cusp/ascmc entry (except armc) shifted by ayanamsa,
// and every speed by ayanamsa_rate (deg/day; 0.0 = no speed correction).

pub fn sidereal_houses_ecl_t0(
    tjde: f64, nonut: bool, armc: f64, eps: f64, nutlo: [f64; 2], lat: f64, hsys: HouseSystem,
    sundec: Option<f64>, t0: f64, ayan_t0: f64, models: &AstroModels, se2: Se2Semantics,
) -> Result<HouseResult, Error>;
// 0.4.0: se2 is #[doc(hidden)] — not exposed; the binding passes Se2Semantics::default().
// Sidereal houses projected onto the ecliptic of the ayanamsa epoch t0. Port of swehouse.c:318-403.

pub fn sidereal_houses_ssypl(
    tjde: f64, nonut: bool, armc: f64, eps: f64, nutlo: [f64; 2], lat: f64, hsys: HouseSystem,
    sundec: Option<f64>, t0: f64, ayan_t0: f64, models: &AstroModels, se2: Se2Semantics,
) -> Result<HouseResult, Error>;
// 0.4.0: se2 is #[doc(hidden)] — not exposed; the binding passes Se2Semantics::default().
// Sidereal houses projected onto the solar-system invariable plane. Port of swehouse.c:425-532.

pub fn house_pos(
    armc: f64, geolat: f64, eps: f64, hsys: HouseSystem, xpin: [f64; 2], sundec: Option<f64>,
) -> Result<f64, Error>;
// Inverse problem: (armc, geolat, eps, hsys, xpin=[ecl.lon, ecl.lat]) -> continuous house
// position 1.0..13.0. Port of swe_house_pos (swehouse.c:2216-2876).
```

---


