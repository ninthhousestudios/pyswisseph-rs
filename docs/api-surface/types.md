# api-surface shard: Types

Extracted from swisseph.rs.dart/docs/api-surface.md @ swisseph-rs rev 14a1df68
(= crates.io swisseph-rs 0.1.0). Generated shard — do not hand-edit; re-extract
from the monolith on crate upgrades. Implementing task: pyswisseph-rs/6.

## Types (→ lib/src/types/, task /23)

All in `src/types.rs` unless noted.

### Newtypes (validated body IDs)

```rust
pub struct FictitiousId(i32); // private inner field; range 40–999 (SE_FICT_OFFSET + index)
impl FictitiousId {
    pub fn new(raw_id: i32) -> crate::Result<Self>;   // validates 40..=999
    pub fn raw_id(self) -> i32;
}

pub struct AsteroidId(i32); // private inner field; MPC number >= 0 (SE_AST_OFFSET + mpc_number)
impl AsteroidId {
    pub fn new(mpc_number: i32) -> crate::Result<Self>;  // validates >= 0
    pub fn mpc_number(self) -> i32;
}

pub struct PlanetMoonId(i32); // private inner field; encoded 0–999 (SE_PLMOON_OFFSET + encoded)
impl PlanetMoonId {
    pub fn new(encoded: i32) -> crate::Result<Self>;  // validates 0..=999
    pub fn encoded(self) -> i32;
}
```
All three: `#[derive(Debug, Clone, Copy, PartialEq, Eq, Hash)]` (+ serde behind feature).

### `Body`

```rust
pub enum Body {
    Sun, Moon, Mercury, Venus, Mars, Jupiter, Saturn, Uranus, Neptune, Pluto,
    MeanNode, TrueNode, MeanApogee, OscuApogee, Earth,
    Chiron, Pholus, Ceres, Pallas, Juno, Vesta,
    IntpApogee, IntpPerigee,
    Fictitious(FictitiousId),
    Asteroid(AsteroidId),
    PlanetMoon(PlanetMoonId),
    EclipticNutation,
}
```
Raw C IDs: `Sun`=0 … `Pluto`=9, `MeanNode`=10, `TrueNode`=11, `MeanApogee`=12,
`OscuApogee`=13, `Earth`=14, `Chiron`=15, `Pholus`=16, `Ceres`=17, `Pallas`=18,
`Juno`=19, `Vesta`=20, `IntpApogee`=21, `IntpPerigee`=22, `EclipticNutation`=-1.
`Fictitious`/`Asteroid`/`PlanetMoon` map through their newtype + crate offset
constants (`FICT_OFFSET`, `AST_OFFSET`, `PLMOON_OFFSET`).

```rust
impl Body {
    pub fn fictitious(raw_id: i32) -> crate::Result<Self>;
    pub fn asteroid(mpc_number: i32) -> crate::Result<Self>;
    pub fn planet_moon(encoded: i32) -> crate::Result<Self>;
    pub fn to_raw_id(self) -> i32;
}
impl TryFrom<i32> for Body { type Error = crate::Error; fn try_from(v: i32) -> Result<Self, Self::Error>; }
```
`#[derive(Debug, Clone, Copy, PartialEq, Eq, Hash)]` (+ serde behind feature).

### `FictitiousBody` (named companion for `Body::Fictitious`, IDs 40–58)

```rust
#[repr(i32)]
pub enum FictitiousBody {
    Cupido = 40, Hades = 41, Zeus = 42, Kronos = 43, Apollon = 44, Admetos = 45,
    Vulkanus = 46, Poseidon = 47, Isis = 48, Nibiru = 49, Harrington = 50,
    NeptuneLeverrier = 51, NeptuneAdams = 52, PlutoLowell = 53, PlutoPickering = 54,
    Vulcan = 55, WhiteMoon = 56, Proserpina = 57, Waldemath = 58,
}
impl From<FictitiousBody> for Body { fn from(f: FictitiousBody) -> Self; }
impl TryFrom<i32> for FictitiousBody { type Error = crate::Error; fn try_from(v: i32) -> Result<Self, Self::Error>; }
```

### `HouseSystem`

```rust
pub enum HouseSystem {
    Equal, Alcabitius, Campanus, EqualMC, Carter, Gauquelin, Horizon, Sunshine,
    SunshineAlt, SavardA, Koch, PullenSD, Morinus, EqualAries, Porphyry, Placidus,
    PullenSR, Regiomontanus, Sripati, PolichPage, KrusinskiPisaGoelzer, Vehlow,
    WholeSign, Meridian, APC,
}
impl HouseSystem {
    pub fn to_char(self) -> u8;         // 'A'..'Y' single-char C house-system code
    pub fn name(self) -> &'static str;  // human-readable name
}
impl TryFrom<u8> for HouseSystem { type Error = crate::Error; fn try_from(v: u8) -> Result<Self, Self::Error>; }
// 'E' also maps to Equal on the TryFrom<u8> path (alias).
```
Char codes: Equal=`A`, Alcabitius=`B`, Campanus=`C`, EqualMC=`D`, Carter=`F`,
Gauquelin=`G`, Horizon=`H`, Sunshine=`I`, SunshineAlt=`i`, SavardA=`J`,
Koch=`K`, PullenSD=`L`, Morinus=`M`, EqualAries=`N`, Porphyry=`O`, Placidus=`P`,
PullenSR=`Q`, Regiomontanus=`R`, Sripati=`S`, PolichPage=`T`,
KrusinskiPisaGoelzer=`U`, Vehlow=`V`, WholeSign=`W`, Meridian=`X`, APC=`Y`.

### `CalendarType`

```rust
#[repr(i32)]
pub enum CalendarType { Julian = 0, Gregorian = 1 }
impl TryFrom<i32> for CalendarType { type Error = crate::Error; fn try_from(v: i32) -> Result<Self, Self::Error>; }
```

### `SiderealMode` (47 variants, `SE_SIDM_*`)

```rust
#[repr(i32)]
pub enum SiderealMode {
    FaganBradley = 0, Lahiri = 1, DeLuce = 2, Raman = 3, Ushashashi = 4,
    Krishnamurti = 5, DjwhalKhul = 6, Yukteshwar = 7, JnBhasin = 8,
    BabylKugler1 = 9, BabylKugler2 = 10, BabylKugler3 = 11, BabylHuber = 12,
    BabylEtpsc = 13, Aldebaran15Tau = 14, Hipparchos = 15, Sassanian = 16,
    GalCent0Sag = 17, J2000 = 18, J1900 = 19, B1950 = 20, Suryasiddhanta = 21,
    SuryasiddhantaMsun = 22, Aryabhata = 23, AryabhataMsun = 24, SsRevati = 25,
    SsCitra = 26, TrueCitra = 27, TrueRevati = 28, TruePushya = 29,
    GalCentRgilbrand = 30, GalEquIau1958 = 31, GalEquTrue = 32, GalEquMula = 33,
    GalAlignMardyks = 34, TrueMula = 35, GalCentMulaWilhelm = 36,
    Aryabhata522 = 37, BabylBritton = 38, TrueSheoran = 39, GalCentCochrane = 40,
    GalEquFiorenza = 41, ValensMoon = 42, Lahiri1940 = 43, LahiriVp285 = 44,
    KrishnamurtiVp291 = 45, LahiriIcrc = 46,
    User = 255,
}
impl SiderealMode {
    pub fn name(self) -> Option<&'static str>; // None only for User
}
impl TryFrom<i32> for SiderealMode { type Error = crate::Error; fn try_from(v: i32) -> Result<Self, Self::Error>; }
```
(See source for the full human-readable name string per variant — every
variant except `User` has one, e.g. `Lahiri` → `"Lahiri"`,
`Aldebaran15Tau` → `"Babylonian/Aldebaran = 15 Tau"`.)

### `EphemerisSource`

```rust
#[non_exhaustive]
pub enum EphemerisSource { Jpl, Swiss, Moshier }
```

### `FileDataKind` / `FileData`

```rust
#[repr(i32)]
pub enum FileDataKind {
    Planet = 0, Moon = 1, MainAsteroid = 2,
    Asteroid = 3,   // Ephemeris::file_data always returns None for this kind (stateless)
    PlanetMoon = 4, // same
}
impl TryFrom<i32> for FileDataKind { type Error = crate::Error; fn try_from(v: i32) -> Result<Self, Self::Error>; }

pub struct FileData {
    pub path: std::path::PathBuf,
    pub start_jd: f64,
    pub end_jd: f64,
    pub denum: i32,
}
```

### Astronomical model enums (`swe_set_astro_models` replacement)

```rust
#[repr(i32)]
pub enum PrecessionModel {
    IAU1976 = 1, Laskar1986 = 2, WillEpsLask = 3, Williams1994 = 4, Simon1994 = 5,
    IAU2000 = 6, Bretagnon2003 = 7, IAU2006 = 8, Vondrak2011 = 9, Owen1990 = 10,
    Newcomb = 11,
    VondrakOwen = 12,  // 0.4.0; default prec_longterm/prec_shortterm (Python: VONDRAK_OWEN)
}

#[repr(i32)]
pub enum NutationModel {
    IAU1980 = 1, IAUCorr1987 = 2, IAU2000A = 3, IAU2000B = 4, Woolard = 5,
}
// IAU2000B is the crate default.

#[repr(i32)]
pub enum DeltaTModel {
    StephensonMorrison1984 = 1, Stephenson1997 = 2, StephensonMorrison2004 = 3,
    EspenakMeeus2006 = 4, StephensonEtc2016 = 5, StephensonEtc2020 = 6,
}
// StephensonEtc2020 is the crate default (since C 2.10.04).

#[repr(i32)]
pub enum SiderealTimeModel {
    IAU1976 = 1, IAU2006 = 2, IersConv2010 = 3, Longterm = 4,
}
// Longterm is the crate default.

#[repr(i32)]
pub enum BiasModel { None = 1, IAU2000 = 2, IAU2006 = 3 }
// IAU2006 is the crate default.

#[repr(i32)]
pub enum JplHorMode { LongAgreement = 1 }

#[repr(i32)]
pub enum JplHoraMode { V1 = 1, V2 = 2, V3 = 3 }
// V3 is the crate default.

pub struct AstroModels {
    pub delta_t: DeltaTModel,
    pub prec_longterm: PrecessionModel,
    pub prec_shortterm: PrecessionModel,
    pub nutation: NutationModel,
    pub bias: BiasModel,
    pub jplhor_mode: JplHorMode,
    pub jplhora_mode: JplHoraMode,
    pub sidereal_time: SiderealTimeModel,
}
impl Default for AstroModels {
    // delta_t: StephensonEtc2020, prec_longterm/prec_shortterm: Vondrak2011,
    // nutation: IAU2000B, bias: IAU2006, jplhor_mode: LongAgreement,
    // jplhora_mode: V3, sidereal_time: Longterm
    fn default() -> Self;
}
```

### Frame/precession direction enums (no C constant — pure Rust ergonomics)

```rust
pub enum FrameTransform { J2000ToGcrs, GcrsToJ2000 }
pub enum PrecessionDirection { J2000ToDate, DateToJ2000 }
```

### `Epsilon` / `Nutation` (small value structs)

```rust
pub struct Epsilon { pub eps: f64, pub sin_eps: f64, pub cos_eps: f64 }
impl Epsilon { pub fn new(eps_rad: f64) -> Self; } // precomputes sin/cos

pub struct Nutation { pub dpsi: f64, pub deps: f64 } // radians
```

### Julian Day newtypes

```rust
pub struct JdTt(pub f64);   // TT (Terrestrial Time) Julian Day
pub struct JdUt1(pub f64);  // UT1 Julian Day
// impl Add<f64>, Sub<f64> (Output = Self), and Sub<Self> (Output = f64) for both,
// via the impl_jd_ops! macro.
```

### UTC types

```rust
pub struct UtcComponents {
    pub year: i32, pub month: i32, pub day: i32,
    pub hour: i32, pub minute: i32, pub second: f64, // second allows up to 60.999... for leap seconds
}

pub struct UtcToJd { pub tt: JdTt, pub ut1: JdUt1 }
```

### `DeltaT` trait

```rust
pub trait DeltaT {
    fn delta_t(&self, jd_ut: JdUt1) -> f64; // days
}
// impl DeltaT for Ephemeris (in context.rs): delegates to crate::deltat::calc_deltat(jd_ut.0, &self.config)
```

### `DegreeParts` (`swe_split_deg` output)

```rust
pub struct DegreeParts {
    pub degrees: i32,          // whole degrees, or zodiac sign index if ZODIACAL flag set
    pub minutes: i32,          // 0-59
    pub seconds: i32,          // 0-59
    pub second_fraction: f64,  // fractional arc-second remainder
    pub sign: i32,             // 0=positive,1=negative, or zodiac sign number
}
```

---


