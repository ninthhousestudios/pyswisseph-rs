# api-surface shard: Error

Extracted from swisseph.rs.dart/docs/api-surface.md @ swisseph-rs rev 14a1df68
(= crates.io swisseph-rs 0.1.0). Generated shard — do not hand-edit; re-extract
from the monolith on crate upgrades. Implementing task: pyswisseph-rs/4.

**Amended for swisseph-rs 0.1.8**: `NoConvergence` added below (the only
public-surface change in 0.1.0 → 0.1.8; see this directory's README).

## Error (→ lib/src/types/exception.dart, task /23)

`src/error.rs`. `pub enum Error`, `#[derive(Debug)]`, implements `std::fmt::Display` +
`std::error::Error`.

```rust
#[non_exhaustive]
pub enum Error {
    InvalidBody(i32),
    UnsupportedFlags(CalcFlags),
    InvalidHouseSystem(u8),
    InvalidSiderealMode(i32),
    InvalidCalendarType(i32),
    InvalidDeltaTModel(i32),
    InvalidPrecessionModel(i32),  // 0.4.0
    InvalidDate { year: i32, month: i32, day: f64 },
    EphemerisNotAvailable { body: Body, source: EphemerisSource },
    BeyondEphemerisLimits { jd_tt: f64, start: f64, end: f64 },
    FileNotFound(PathBuf),
    FileFormat(String),
    CircumpolarBody,
    InvalidTime { hour: i32, minute: i32, second: f64 }, // second may be up to 61 (leap sec)
    InvalidLeapSecond { year: i32, month: i32, day: i32 },
    UnsupportedEphemeris(EphemerisSource),
    SiderealModeRequiresFixedStars(SiderealMode),
    NoConvergence, // an iterative search (e.g. a crossing refinement) failed to converge
    CError(String), // catch-all, ported from C's string-buffer error reporting
}
```

Crate-root alias: `pub type Result<T> = std::result::Result<T, Error>;` (in `lib.rs`).

---


