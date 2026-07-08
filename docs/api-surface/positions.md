# api-surface shard: Ephemeris positions (fixstar entries also in stars shard)

Extracted from swisseph.rs.dart/docs/api-surface.md @ swisseph-rs rev 14a1df68
(= crates.io swisseph-rs 0.1.0). Generated shard — do not hand-edit; re-extract
from the monolith on crate upgrades. Implementing task: pyswisseph-rs/10.

## Ephemeris — positions (→ task /27)

```rust
#[doc(alias = "swe_calc")]
pub fn calc(&self, jd_tt: f64, body: Body, flags: CalcFlags) -> Result<CalcResult, Error>;

pub fn calc_with_config(
    &self, jd_tt: f64, body: Body, flags: CalcFlags, config: &EphemerisConfig,
) -> Result<CalcResult, Error>;
// calc() with a per-call config override (e.g. different topographic position)
// without constructing a new Ephemeris.

#[doc(alias = "swe_calc_ut")]
pub fn calc_ut(&self, jd_ut: f64, body: Body, flags: CalcFlags) -> Result<CalcResult, Error>;

pub fn calc_ut_with_config(
    &self, jd_ut: f64, body: Body, flags: CalcFlags, config: &EphemerisConfig,
) -> Result<CalcResult, Error>;

#[doc(alias = "swe_calc_pctr")]
pub fn calc_pctr(
    &self, jd_tt: f64, body: Body, center: Body, flags: CalcFlags,
) -> Result<CalcResult, Error>;
// Planetocentric position of `body` as seen from `center`. Swiss/JPL only
// (Moshier and body==center both error). Strips HELCTR/BARYCTR from flags internally.

#[doc(alias = "swe_fixstar2")]
pub fn fixstar2(&self, star: &str, jd_tt: f64, flags: CalcFlags) -> Result<(String, CalcResult), Error>;
// star searched case-insensitively; returns (canonical_name = "traditional,bayer", result).

pub fn fixstar2_with_config(
    &self, star: &str, jd_tt: f64, flags: CalcFlags, config: &EphemerisConfig,
) -> Result<(String, CalcResult), Error>;

#[doc(alias = "swe_fixstar2_ut")]
pub fn fixstar2_ut(&self, star: &str, jd_ut: f64, flags: CalcFlags) -> Result<(String, CalcResult), Error>;

#[doc(alias = "swe_fixstar2_mag")]
pub fn fixstar2_mag(&self, star: &str) -> Result<(String, f64), Error>;
// Catalog-file lookup only (built-in reference stars unavailable via this fn).
```

---


