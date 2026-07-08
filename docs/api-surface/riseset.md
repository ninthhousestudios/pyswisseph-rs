# api-surface shard: Rise/set/transit

Extracted from swisseph.rs.dart/docs/api-surface.md @ swisseph-rs rev 14a1df68
(= crates.io swisseph-rs 0.1.0). Generated shard — do not hand-edit; re-extract
from the monolith on crate upgrades. Implementing task: pyswisseph-rs/17.

## Ephemeris — rise/set/transit (→ task /31)

```rust
#[doc(alias = "swe_rise_trans_true_hor")]
pub fn rise_trans_true_hor(
    &self, tjd_ut: f64, body: Body, starname: Option<&str>, epheflag: CalcFlags,
    rsmi: RiseSetFlags, geopos: [f64; 3], atpress: f64, attemp: f64, horhgt: f64,
) -> Result<RiseSetResult, Error>;
// starname selects a fixed star (ignoring body); horhgt = local horizon height, deg
// (-100 = auto-dip from geopos[2]). Full-precision algorithm. Err(CircumpolarBody) possible.

#[doc(alias = "swe_rise_trans")]
pub fn rise_trans(
    &self, tjd_ut: f64, body: Body, starname: Option<&str>, epheflag: CalcFlags,
    rsmi: RiseSetFlags, geopos: [f64; 3], atpress: f64, attemp: f64,
) -> Result<RiseSetResult, Error>;
// Dispatches to a fast algorithm when eligible (not fixed star; RISE/SET only; no
// FORCE_SLOW/twilight; body in Sun..TrueNode; |lat|<=60, or <=65 for Sun); otherwise
// falls back to rise_trans_true_hor(horhgt=0.0).
```

### `RiseSetResult` (`src/riseset.rs`)

```rust
pub struct RiseSetResult {
    pub time: f64, // Julian Day (UT) of the rise/set/transit event
}
```
Plain data struct — no `impl` block with public methods; no free public functions
in `riseset.rs` (`rise_trans_true_hor`/`rise_set_fast` are `pub(crate)`).

---


