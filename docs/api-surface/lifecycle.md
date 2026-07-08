# api-surface shard: Ephemeris lifecycle + CalcResult

Extracted from swisseph.rs.dart/docs/api-surface.md @ swisseph-rs rev 14a1df68
(= crates.io swisseph-rs 0.1.0). Generated shard — do not hand-edit; re-extract
from the monolith on crate upgrades. Implementing task: pyswisseph-rs/8.

## Ephemeris — lifecycle (→ lib/src/ephemeris.dart, task /22)

All in `src/context.rs`, `impl Ephemeris`. `Ephemeris` holds read-only config
+ opened files; every method takes `&self` (no `&mut self` anywhere);
`Send + Sync` by construction (no mutable state, no caching).

```rust
pub struct Ephemeris { /* private fields: config, user_tidal_acceleration, leap_seconds,
                          planet/moon/asteroid/planet_moon files (feature-gated),
                          jpl_file (feature-gated), stars, fictitious_catalog */ }

impl Ephemeris {
    #[doc(alias = "swe_set_ephe_path")] // + swe_set_topo, swe_set_sid_mode, etc. (constructor consolidates all swe_set_* calls)
    pub fn new(config: EphemerisConfig) -> crate::Result<Self>;
    // Opens configured .se1/JPL files, loads star + fictitious-planet catalogs,
    // resolves tidal_acceleration from the opened file's DE number if unset.

    pub fn config(&self) -> &EphemerisConfig;

    pub fn effective_config<'a>(
        &self, flags: CalcFlags, config: &'a EphemerisConfig,
    ) -> std::borrow::Cow<'a, EphemerisConfig>;
    // Resolves per-call effective config when flags request a different ephemeris
    // source than configured; clamps to what's actually loaded (Jpl→Swiss→Moshier
    // fallback cascade) and adjusts tidal_acceleration accordingly.

    pub fn leap_seconds(&self) -> &[i32];
}

impl DeltaT for Ephemeris {
    fn delta_t(&self, jd_ut: JdUt1) -> f64; // delegates to crate::deltat::calc_deltat
}
```

### `CalcResult`

```rust
#[derive(Clone, Copy)]
pub struct CalcResult {
    pub data: [f64; 6],       // position [0..3] + speed [3..6] (layout depends on flags)
    pub flags_used: CalcFlags, // flags actually applied (detect fallbacks by comparing to requested)
}
```

---


