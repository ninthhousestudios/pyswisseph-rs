# api-surface shard: Ephemeris ayanamsa

Extracted from swisseph.rs.dart/docs/api-surface.md @ swisseph-rs rev 14a1df68
(= crates.io swisseph-rs 0.1.0). Generated shard — do not hand-edit; re-extract
from the monolith on crate upgrades. Implementing task: pyswisseph-rs/12.

## Ephemeris — ayanamsa (→ task /29)

```rust
#[doc(alias = "swe_get_ayanamsa_ex")]
pub fn get_ayanamsa_ex(&self, jd_tt: f64, flags: CalcFlags) -> Result<f64, Error>;
// Nutation added unless NONUT set.

pub fn get_ayanamsa_ex_with_config(
    &self, jd_tt: f64, flags: CalcFlags, config: &EphemerisConfig,
) -> Result<f64, Error>;

#[doc(alias = "swe_get_ayanamsa_ex_ut")]
pub fn get_ayanamsa_ut(&self, jd_ut: f64, flags: CalcFlags) -> Result<f64, Error>;

#[doc(alias = "swe_get_ayanamsa")]
pub fn get_ayanamsa(&self, jd_tt: f64) -> Result<f64, Error>;
// Legacy accessor (no nutation), no flags param (internally CalcFlags::empty()).
```

Ayanamsa name is `SiderealMode::name(self) -> Option<&'static str>` (in
types.rs, above) — there is no separate free `get_ayanamsa_name` function in
this crate.

### Free functions in `src/ayanamsa.rs` (module-level, not `Ephemeris` methods)

```rust
pub fn get_ayanamsa_ex(
    config: &EphemerisConfig, jd_tt: f64, flags: CalcFlags, models: &AstroModels,
) -> Result<f64, Error>;
// Core computation, no nutation. Matches swi_get_ayanamsa_ex. (Ephemeris::get_ayanamsa
// calls this variant directly with CalcFlags::empty().)

pub fn get_aya_correction(config: &EphemerisConfig, flags: CalcFlags, models: &AstroModels) -> f64;
// Precession-model correction; 0 when not applicable.

pub fn get_ayanamsa_ex_nut(
    config: &EphemerisConfig, jd_tt: f64, flags: CalcFlags, models: &AstroModels,
) -> Result<f64, Error>;
// Public ayanamsa with nutation added (unless NONUT). Matches swe_get_ayanamsa_ex.

pub fn get_ayanamsa_with_speed(
    config: &EphemerisConfig, jd_tt: f64, flags: CalcFlags, models: &AstroModels,
) -> Result<[f64; 2], Error>;
// [ayanamsa_deg, speed_deg_per_day]. Matches swi_get_ayanamsa_with_speed.
```
(`AyaInit`, the `AYANAMSA` table, and `FIXED_STAR_INDICES` are `pub(crate)`,
not part of the public surface.)

---


