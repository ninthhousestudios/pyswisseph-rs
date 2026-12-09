# api-surface shard: Fixed stars (fixstar methods + stars module)

Extracted from swisseph.rs.dart/docs/api-surface.md @ swisseph-rs rev 14a1df68
(= crates.io swisseph-rs 0.1.0). Generated shard — do not hand-edit; re-extract
from the monolith on crate upgrades. Implementing task: pyswisseph-rs/21.

Excerpt below is from the monolith's §Ephemeris — positions (also present in
the positions shard); `impl Ephemeris` methods.

```rust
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


### `src/stars.rs`

```rust
#[derive(Clone, Debug)]
pub struct Star {
    pub name: String,    // traditional name (e.g. "Sirius"), or empty for Bayer-only records
    pub bayer: String,   // Bayer/Flamsteed designation (e.g. "alfCMa")
    pub skey: String,    // normalized search key
    pub epoch: f64,      // 0.0 = ICRS, else Julian-year epoch (e.g. 1950.0, 2000.0)
    pub ra: f64,         // radians, at epoch
    pub de: f64,         // radians, at epoch
    pub ramot: f64,      // proper motion RA, radians/century (already / cos(de))
    pub demot: f64,      // proper motion dec, radians/century
    pub radvel: f64,     // AU/century
    pub parall: f64,     // radians
    pub mag: f64,        // visual magnitude
}

pub struct StarCatalog {
    pub bayer_records: Vec<Star>,  // unique-Bayer records, sorted by skey
    pub named_records: Vec<Star>,  // records with a non-empty traditional name
    // private: by_bayer / by_name HashMap indices
}
impl StarCatalog {
    pub fn empty() -> Self;
    pub fn n_real(&self) -> usize;
    pub fn n_named(&self) -> usize;
    pub fn search(&self, input: &str) -> Result<Star, Error>;
    // by sequential number, Bayer designation (","-prefixed, optional trailing "%" wildcard),
    // or traditional name.
}

pub fn builtin_star(input: &str, se2: Se2Semantics) -> Option<Star>;
// 0.4.0: se2 is #[doc(hidden)] (no semver guarantee) — not exposed; the binding
// passes Se2Semantics::default() and Python keeps builtin_star(input).
// Hardcoded fallback records for the 8 ayanamsa reference stars (port of get_builtin_star);
// checked before catalog search so these resolve without sefstars.txt.

pub fn load_catalog(ephe_path: Option<&Path>) -> StarCatalog;
// Loads from ephe_path/sefstars.txt; empty catalog on any failure.
```

---


