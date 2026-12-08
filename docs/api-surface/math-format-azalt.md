# api-surface shard: math, format, azalt

Extracted from swisseph.rs.dart/docs/api-surface.md @ swisseph-rs rev 14a1df68
(= crates.io swisseph-rs 0.1.0). Generated shard — do not hand-edit; re-extract
from the monolith on crate upgrades. Implementing task: pyswisseph-rs/14.

### `src/azalt.rs`

```rust
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum RefracDir { TrueToApp, AppToTrue }       // SE_TRUE_TO_APP / SE_APP_TO_TRUE

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum AzAltDir { EclToHor, EquToHor }           // SE_ECL2HOR / SE_EQU2HOR

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum HorDir { HorToEcl, HorToEqu }             // SE_HOR2ECL / SE_HOR2EQU

pub fn refrac(inalt: f64, atpress: f64, attemp: f64, dir: RefracDir) -> f64;
// Port of swe_refrac: true<->apparent altitude, sea-level, no dip. atpress hPa, attemp °C.

pub fn refrac_extended(
    inalt: f64, geoalt: f64, atpress: f64, attemp: f64, lapse_rate: f64,
    dir: RefracDir, dret: &mut [f64; 4],
) -> f64;
// Port of swe_refrac_extended. geoalt = height above sea (m). dret out-param =
// [true alt, apparent alt, refraction, horizon dip] deg. Above horizon iff dret[0] != dret[1].

pub fn azalt(
    dir: AzAltDir, armc: f64, eps_true: f64, geopos: [f64; 3], atpress: f64,
    attemp: f64, lapse_rate: f64, xin: [f64; 2],
) -> [f64; 3];
// Pure geometry core of swe_azalt given precomputed armc/eps_true. geopos=[lon(unused),
// lat,height]. xin=[lon/RA,lat/dec] deg. Returns [azimuth(from south,cw via west), true alt,
// apparent alt] deg. (Ephemeris::azalt wraps this with its own armc/eps computation.)

pub fn azalt_rev(dir: HorDir, armc: f64, eps_true: f64, geolat: f64, xin: [f64; 2]) -> [f64; 2];
// Pure geometry core of swe_azalt_rev. Does NOT de-refract. xin=[azimuth,true alt] deg.
// Returns [lon/RA, lat/dec] deg.
```

### `Ephemeris::azalt` / `azalt_rev` (`src/context.rs` — wrap the free functions above with ARMC/obliquity setup)

```rust
#[doc(alias = "swe_azalt")]
pub fn azalt(
    &self, tjd_ut: f64, dir: AzAltDir, geopos: [f64; 3], atpress: f64, attemp: f64,
    lapse_rate: f64, xin: [f64; 2],
) -> [f64; 3];

#[doc(alias = "swe_azalt_rev")]
pub fn azalt_rev(&self, tjd_ut: f64, dir: HorDir, geopos: [f64; 3], xin: [f64; 2]) -> [f64; 2];
```

### `src/math.rs` (pure free-function module; `DegreeParts` return type is in types.rs)

```rust
pub const OWEN_T0S: [f64; 5] = [-3392455.5, -470455.5, 2451544.5, 5373544.5, 8295544.5];
// Owen 1990 Chebyshev-interval reference epochs (JD, TT).

pub fn normalize_degrees(x: f64) -> f64;      // -> [0, 360)
pub fn normalize_radians(x: f64) -> f64;      // -> [0, 2π)
pub fn mod_2pi(x: f64) -> f64;                // reduce into [0, 2π), no near-zero snapping
pub fn mods3600(x: f64) -> f64;               // reduce centisecond angle into [0, 1_296_000)
pub fn diff_degrees_norm(p1: f64, p2: f64) -> f64; // p1-p2, unsigned, [0,360)
pub fn diff_degrees(p1: f64, p2: f64) -> f64;      // p1-p2, signed, [-180,180)
pub fn diff_radians(p1: f64, p2: f64) -> f64;      // p1-p2, signed, [-π,π)
pub fn midpoint_degrees(x1: f64, x0: f64) -> f64;  // shorter-arc midpoint, degrees
pub fn midpoint_radians(x1: f64, x0: f64) -> f64;  // shorter-arc midpoint, radians
pub fn csnorm(p: i32) -> i32;                 // normalize centisecond angle to [0, DEG360)
pub fn difcsn(p1: i32, p2: i32) -> i32;       // p1-p2, unsigned, [0, DEG360) centiseconds
pub fn difcs2n(p1: i32, p2: i32) -> i32;      // p1-p2, signed, [-DEG180, DEG180) centiseconds
pub fn d2l(x: f64) -> i32;                    // round-half-away-from-zero (C d2l)
pub fn chebyshev_eval(x: f64, coeffs: &[f64]) -> f64;   // Broucke/Clenshaw recurrence
pub fn chebyshev_deriv(x: f64, coeffs: &[f64]) -> f64;  // derivative, same recurrence
pub fn cross_prod(a: [f64; 3], b: [f64; 3]) -> [f64; 3];        // swi_cross_prod
pub fn dot_prod_unit(x: [f64; 3], y: [f64; 3]) -> f64;          // swi_dot_prod_unit, clamped [-1,1]
pub fn rotate_x(pos: [f64; 3], eps: f64) -> [f64; 3];           // rotate about X, eps radians
pub fn rotate_x_sincos(pos: [f64; 3], sineps: f64, coseps: f64) -> [f64; 3];
pub fn cartesian_to_polar(x: [f64; 3]) -> [f64; 3];             // -> [lon, lat, dist] radians
pub fn polar_to_cartesian(l: [f64; 3]) -> [f64; 3];
pub fn cartesian_to_polar_with_speed(x: [f64; 6]) -> [f64; 6];  // + speed components
pub fn polar_to_cartesian_with_speed(l: [f64; 6]) -> [f64; 6];
pub fn cotrans(xpo: [f64; 3], eps: f64) -> [f64; 3];
// Rotate polar position [lon,lat,dist] (degrees,degrees,any) about X by obliquity eps (degrees)
// — the ecliptic/equatorial coordinate swap. THIS is the crate's "cotrans".
pub fn cotrans_with_speed(xpo: [f64; 6], eps: f64) -> [f64; 6];
// Like cotrans but also rotates speed components. THIS is the crate's "cotrans_sp"
// equivalent — the crate does not have a function literally named cotrans_sp.
pub fn split_degrees(ddeg: f64, flags: SplitDegFlags) -> DegreeParts;
// Port of swe_split_deg.
pub fn split_degrees_for_mode(ddeg: f64, flags: SplitDegFlags, sidereal_mode: Option<SiderealMode>) -> DegreeParts;
// 0.3.0 amendment. split_degrees passes None. Only NAKSHATRA reads the mode: TrueSheoran (and
// User, a reproduced C quirk) shifts the input by 3°20'.
pub fn poly_eval(coeffs: &[f64], x: f64) -> f64; // Horner's method, coeffs lowest-degree first
pub fn find_maximum(y00: f64, y11: f64, y2: f64, dx: f64) -> (f64, f64);
// Parabola-fit extremum through 3 equally-spaced samples. Port of find_maximum (swecl.c).
// Returns (dxret, yret): dxret relative to y2 sample.
pub fn find_zero(y00: f64, y11: f64, y2: f64, dx: f64) -> Option<(f64, f64)>;
// Parabola-fit root(s), same sample convention. Port of find_zero (swecl.c). None if the
// parabola never crosses zero.
pub fn armc_to_mc(armc_deg: f64, eps_deg: f64) -> f64; // swi_armc_to_mc
pub fn owen_t0_icof(jd: f64) -> (f64, usize); // selects Owen 1990 Chebyshev interval for jd
pub fn owen_chebyshev_basis(jd: f64) -> (usize, [f64; 10]); // Owen 1990 basis T_0..T_9 at jd
```

### `src/format.rs`

```rust
pub fn csroundsec(x: i32) -> i32;
// Round centisecond angle to nearest arcsecond, with zodiac-boundary guard
// (rounding up to exactly a 30° boundary rounds down instead). Port of swe_csroundsec.

pub fn cs2timestr(t: i32, sep: char, suppress_zero: bool) -> String;
// "HH:MM:SS" (or "HH:MM" if suppress_zero and seconds==0). Port of swe_cs2timestr.

pub fn cs2lonlatstr(t: i32, pchar: char, mchar: char) -> String;
// Longitude/latitude string with direction letter (mchar if negative, pchar if positive);
// seconds suppressed when zero; leading degree zeros suppressed. Port of swe_cs2lonlatstr.

pub fn cs2degstr(t: i32) -> String;
// Degrees-within-sign (" D°MM'SS"). TRUNCATES (no rounding), wraps into [0,30°).
// Port of swe_cs2degstr.
```


