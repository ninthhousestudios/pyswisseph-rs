# api-surface shard: Heliacal (summary + detail)

Extracted from swisseph.rs.dart/docs/api-surface.md @ swisseph-rs rev 14a1df68
(= crates.io swisseph-rs 0.1.0). Generated shard — do not hand-edit; re-extract
from the monolith on crate upgrades. Implementing task: pyswisseph-rs/20.

## Ephemeris — heliacal (→ task /34)

_(See heliacal.rs subsection below the Ephemeris method list.)_

```rust
#[doc(alias = "swe_vis_limit_mag")]
pub fn vis_limit_mag(
    &self, tjd_ut: f64, dgeo: &[f64; 3], datm: &mut [f64; 4], dobs: &mut [f64; 6],
    object_name: &str, epheflag: CalcFlags, helflag: HeliacalFlags,
) -> Result<VisLimitResult, Error>;
// dgeo=[lon(east+),lat(north+),altitude(m)]. datm=[pressure hPa,temp °C,humidity 0-1,extinction].
// dobs=[age,Snellen ratio,0=naked/1=binocular/2=telescope,magnification,aperture_mm,0].

#[doc(alias = "swe_topo_arcus_visionis")]
pub fn topo_arcus_visionis(
    &self, tjd_ut: f64, dgeo: &[f64; 3], datm: &mut [f64; 4], dobs: &mut [f64; 6],
    helflag: HeliacalFlags, mag: f64, azi_obj: f64, alt_obj: f64, azi_sun: f64,
    azi_moon: f64, alt_moon: f64,
) -> Result<f64, Error>; // degrees

#[doc(alias = "swe_heliacal_angle")]
pub fn heliacal_angle(
    &self, tjd_ut: f64, dgeo: &[f64; 3], datm: &mut [f64; 4], dobs: &mut [f64; 6],
    helflag: HeliacalFlags, mag: f64, azi_obj: f64, azi_sun: f64, azi_moon: f64, alt_moon: f64,
) -> Result<HeliacalAngleResult, Error>;

#[doc(alias = "swe_heliacal_pheno_ut")]
pub fn heliacal_pheno_ut(
    &self, tjd_ut: f64, dgeo: &[f64; 3], datm: &mut [f64; 4], dobs: &mut [f64; 6],
    object_name: &str, event: HeliacalEventType, epheflag: CalcFlags, helflag: HeliacalFlags,
) -> Result<HeliacalPheno, Error>;

#[doc(alias = "swe_heliacal_ut")]
pub fn heliacal_ut(
    &self, tjd_start_ut: f64, dgeo: &[f64; 3], datm: &mut [f64; 4], dobs: &mut [f64; 6],
    object_name: &str, event: HeliacalEventType, epheflag: CalcFlags, helflag: HeliacalFlags,
) -> Result<HeliacalEvent, Error>;
// Finds next heliacal event (morning first, evening last, evening first, morning last,
// acronychal rising/setting) for object_name after tjd_start_ut.
```

---


## Ephemeris — heliacal detail (`src/heliacal.rs`)

Module: heliacal visibility (first/last sightings of a body near the Sun) —
port of Swiss Ephemeris `swehel.c`. The `Ephemeris` methods
(`vis_limit_mag`, `topo_arcus_visionis`, `heliacal_angle`,
`heliacal_pheno_ut`, `heliacal_ut`) are listed above in the "Ephemeris —
heliacal" section; this subsection covers the result types, enum, and the
large set of module-level free functions this crate exposes as `pub`
(atmospheric/optical model internals — mostly not called directly by
`Ephemeris` methods' callers, but public and available).

### `HeliacalEventType`

```rust
#[repr(i32)]
pub enum HeliacalEventType {
    MorningFirst = 1,       // first visibility in the morning sky before sunrise
    EveningLast = 2,        // last visibility in the evening sky after sunset
    EveningFirst = 3,       // first visibility in the evening sky after sunset
    MorningLast = 4,        // last visibility in the morning sky before sunrise
    AcronymchalRising = 5,  // acronychal (cosmical) rising: body rises as Sun sets
    AcronymchalSetting = 6, // acronychal (cosmical) setting: body sets as Sun rises
}
impl TryFrom<i32> for HeliacalEventType { type Error = crate::Error; fn try_from(v: i32) -> Result<Self, Self::Error>; }
```

### Result structs

```rust
#[derive(Debug, Clone)]
pub struct VisLimitResult {
    pub limiting_magnitude: f64,  // dret[0]; -100.0 sentinel if below_horizon
    pub altitude_object: f64,     // dret[1], true topocentric altitude, degrees
    pub azimuth_object: f64,      // dret[2], degrees
    pub altitude_sun: f64,        // dret[3]; -90 under VISLIM_DARK
    pub azimuth_sun: f64,         // dret[4]; 0 under VISLIM_DARK
    pub altitude_moon: f64,       // dret[5]; -90 if object is Moon or VISLIM_DARK/VISLIM_NOMOON
    pub azimuth_moon: f64,        // dret[6]; same conditions
    pub magnitude_object: f64,    // dret[7], actual apparent visual magnitude
    pub vision: VisLimFlags,      // scotopic/mixed vision-mode flags
    pub below_horizon: bool,
}

#[derive(Debug, Clone, Copy)]
pub struct HeliacalAngleResult {
    pub optimal_altitude: f64,   // object's altitude at the optimum, degrees
    pub arcus_visionis: f64,     // arcus visionis at the optimum, degrees
    pub sun_altitude_diff: f64,  // optimal_altitude - arcus_visionis
}

#[derive(Debug, Clone, Copy)]
pub struct HeliacalPheno {  // port of swe_heliacal_pheno_ut's 28-element dret[]
    pub tc_altitude: f64,            // dret[0], topocentric altitude, degrees
    pub tc_apparent_altitude: f64,   // dret[1], topocentric apparent (refracted) altitude
    pub gc_altitude: f64,            // dret[2], geocentric altitude
    pub azimuth_object: f64,         // dret[3]
    pub tc_sun_altitude: f64,        // dret[4]
    pub sun_azimuth: f64,            // dret[5]
    pub tav_act: f64,                // dret[6], actual topocentric arcus visionis
    pub arcv_act: f64,               // dret[7], actual (parallax-corrected) arcus visionis
    pub daz_act: f64,                // dret[8], actual Sun/object azimuth difference
    pub arcl_act: f64,               // dret[9], actual Sun/object longitude difference (great circle)
    pub kact: f64,                   // dret[10], extinction coefficient at Sun's altitude
    pub min_tav: f64,                // dret[11], smallest topocentric arcus visionis found in search
    pub t_first_vr: f64,             // dret[12], JD UT first possibly visible
    pub t_best_vr: f64,              // dret[13], JD UT best (optimum) visible
    pub t_last_vr: f64,              // dret[14], JD UT last possibly visible
    pub t_best_yallop: f64,          // dret[15], optimum time per Yallop's criterion, Moon only
    pub w_moon: f64,                 // dret[16], crescent width of Moon, Moon only
    pub q_yallop: f64,               // dret[17], Yallop's q-test value, Moon only
    pub q_crit: f64,                 // dret[18], Yallop visibility-grade classification, Moon only
    pub par_o: f64,                  // dret[19], object's parallax, degrees
    pub magn_o: f64,                 // dret[20], object's actual apparent visual magnitude
    pub rise_o: f64,                 // dret[21], object's rise/set time, JD UT
    pub rise_s: f64,                 // dret[22], Sun's rise/set time, JD UT
    pub lag: f64,                    // dret[23], time lag between object's and Sun's rise/set, days
    pub t_vis_vr: f64,               // dret[24], duration of visibility window, days
    pub l_moon: f64,                 // dret[25], crescent length of Moon, Moon only
    pub elongation: f64,             // dret[26], degrees
    pub illumination: f64,           // dret[27], illuminated fraction of disc, percent
}
impl HeliacalPheno {
    pub fn as_array(&self) -> [f64; 28]; // flattens fields in declaration order, matching C's dret[]
}

#[derive(Debug, Clone, Copy)]
pub struct HeliacalEvent {
    pub start_visible: f64,       // beginning of visibility (or the single instant for arc_vis path)
    pub optimum_visibility: f64,  // 0.0 if arc_vis path or NO_DETAILS
    pub end_visible: f64,         // 0.0 if arc_vis path or NO_DETAILS
}
```

### Free functions (module-level `pub fn`, not `Ephemeris` methods)

Naming resolution / defaults:
```rust
pub fn object_to_body(name: &str) -> Option<Body>;
// planet name / "moon" / leading asteroid number -> Body; None for fixed stars.
pub fn tolower_string_star(name: &str) -> String;
// lowercases, preserving case of a comma-separated star-designation suffix.
pub fn default_heliacal_parameters(datm: &mut [f64; 4], dgeo: &[f64; 3], dobs: &mut [f64; 6], helflag: HeliacalFlags);
// fills unset atmospheric/observer parameters with standard-atmosphere/naked-eye defaults.
```

Atmosphere / optics / brightness model (mostly ports of individual `swehel.c` static helpers, exposed `pub` here):
```rust
pub fn tanh_manual(x: f64) -> f64;
pub fn kelvin(temp: f64) -> f64;
pub fn topo_alt_from_app_alt(app_alt: f64, temp_e: f64, pres_e: f64) -> f64;
pub fn app_alt_from_topo_alt(topo_alt: f64, temp_e: f64, pres_e: f64, helflag: HeliacalFlags) -> f64;
pub fn hour_angle(topo_alt: f64, topo_decl: f64, lat: f64) -> f64;
pub fn distance_angle(lat_a: f64, long_a: f64, lat_b: f64, long_b: f64) -> f64;
pub fn temp_e_from_temp_s(temp_s: f64, height_eye: f64, lapse: f64) -> f64;
pub fn pres_e_from_pres_s(temp_s: f64, press: f64, height_eye: f64) -> f64;
pub fn kw(height_eye: f64, temp_s: f64, rh: f64) -> f64;               // water-vapor extinction
pub fn koz(alt_s: f64, sunra: f64, lat: f64) -> f64;                    // ozone extinction
pub fn kr(alt_s: f64, height_eye: f64) -> f64;                          // Rayleigh extinction
pub fn ka(alt_s: f64, sunra: f64, lat: f64, height_eye: f64, temp_s: f64, rh: f64, vr: f64) -> f64; // aerosol extinction
pub fn kt(alt_s: f64, sunra: f64, lat: f64, height_eye: f64, temp_s: f64, rh: f64, vr: f64, ext_type: i32) -> f64;
// total extinction; ext_type: 0=aerosol,1=water,2=Rayleigh,3=ozone,4=all combined
pub fn airmass(app_alt_o: f64, press: f64) -> f64;
pub fn xext(scale_h: f64, zend: f64, press: f64) -> f64;
pub fn xlay(scale_h: f64, zend: f64, press: f64) -> f64;
pub fn deltam(alt_o: f64, alt_s: f64, sunra: f64, lat: f64, height_eye: f64, datm: &[f64; 4], helflag: HeliacalFlags) -> f64;
pub fn cva(b: f64, sn: f64, helflag: HeliacalFlags) -> f64;             // critical visual acuity, degrees
pub fn pupil_dia(age: f64, b: f64) -> f64;                              // mm
pub fn optic_factor(bback: f64, k_x: f64, dobs: &[f64; 6], is_moon: bool, type_factor: i32, helflag: HeliacalFlags) -> f64;
pub fn moons_brightness(dist: f64, phasemoon: f64) -> f64;
pub fn moon_phase(alt_m: f64, azi_m: f64, alt_s: f64, azi_s: f64) -> f64;
pub fn bn(alt_o: f64, jdn_days_ut: f64, alt_s: f64, sunra: f64, lat: f64, height_eye: f64, datm: &[f64; 4], helflag: HeliacalFlags) -> f64;
// natural night-sky background brightness, nL (11-yr solar-cycle modulated)
pub fn bm(alt_o: f64, azi_o: f64, alt_m: f64, azi_m: f64, alt_s: f64, azi_s: f64, sunra: f64, lat: f64, height_eye: f64, datm: &[f64; 4], helflag: HeliacalFlags) -> f64;
// sky background from scattered moonlight, nL
pub fn btwi(alt_o: f64, azi_o: f64, alt_s: f64, azi_s: f64, sunra: f64, lat: f64, height_eye: f64, datm: &[f64; 4], helflag: HeliacalFlags) -> f64;
// twilight sky background, nL
pub fn bday(alt_o: f64, azi_o: f64, alt_s: f64, azi_s: f64, sunra: f64, lat: f64, height_eye: f64, datm: &[f64; 4], helflag: HeliacalFlags) -> f64;
// daytime sky background, nL
pub fn bcity(value: f64) -> f64; // clamps city-light brightness contribution >= 0
pub fn bsky(alt_o: f64, azi_o: f64, alt_m: f64, azi_m: f64, jdn_days_ut: f64, alt_s: f64, azi_s: f64, sunra: f64, lat: f64, height_eye: f64, datm: &[f64; 4], helflag: HeliacalFlags) -> f64;
// total sky background, nL (twilight/day + moonlight + city + night components)
pub fn sun_ra(jdn_days_ut: f64) -> f64; // crude calendar approximation, degrees
```

Ephemeris-dependent geometry / search (take `eph: &Ephemeris`):
```rust
pub fn object_loc(eph: &Ephemeris, jd_ut: f64, dgeo: &[f64; 3], datm: &[f64; 4], object_name: &str, angle: i32, epheflag: CalcFlags, helflag: HeliacalFlags) -> Result<f64, Error>;
// angle: 0=apparent alt,1=azimuth,2=RA,3=ecl.lon,4=apparent-refracted alt,5=dec,6=ecl.lat,7=geocentric alt
pub fn azalt_cart(eph: &Ephemeris, jd_ut: f64, dgeo: &[f64; 3], datm: &[f64; 4], object_name: &str, epheflag: CalcFlags, helflag: HeliacalFlags) -> Result<[f64; 6], Error>;
pub fn magnitude(eph: &Ephemeris, jd_ut: f64, dgeo: &[f64; 3], object_name: &str, epheflag: CalcFlags, helflag: HeliacalFlags) -> Result<f64, Error>;
pub fn calc_rise_and_set(eph: &Ephemeris, tjd_start: f64, ipl: Body, dgeo: &[f64; 3], datm: &[f64; 4], eventflag: RiseSetFlags, epheflag: CalcFlags, helflag: HeliacalFlags) -> Result<f64, Error>;
// fast direct-search algorithm, valid |latitude| < 63°
pub fn my_rise_trans(eph: &Ephemeris, tjd: f64, ipl: Body, starname: Option<&str>, eventtype: RiseSetFlags, epheflag: CalcFlags, helflag: HeliacalFlags, dgeo: &[f64; 3], datm: &[f64; 4]) -> Result<f64, Error>;
pub fn rise_set(eph: &Ephemeris, jdn_days_ut: f64, dgeo: &[f64; 3], datm: &[f64; 4], object_name: &str, rs_event: RiseSetFlags, epheflag: CalcFlags, helflag: HeliacalFlags, rim: i32) -> Result<f64, Error>;
// rim == 0 forces disc-center timing
pub fn vis_lim_magn(dobs: &[f64; 6], alt_o: f64, azi_o: f64, alt_m: f64, azi_m: f64, jdn_days_ut: f64, alt_s: f64, azi_s: f64, sunra: f64, lat: f64, height_eye: f64, datm: &[f64; 4], helflag: HeliacalFlags) -> (f64, VisLimFlags);
// port of VisLimMagn
pub fn vis_limit_mag(eph: &Ephemeris, tjd_ut: f64, dgeo: &[f64; 3], datm: &mut [f64; 4], dobs: &mut [f64; 6], object_name: &str, epheflag: CalcFlags, helflag: HeliacalFlags) -> Result<VisLimitResult, Error>;
// port of swe_vis_limit_mag (delegate target of Ephemeris::vis_limit_mag)
pub fn topo_arc_visionis(magn: f64, dobs: &[f64; 6], alt_o: f64, azi_o: f64, alt_m: f64, azi_m: f64, jdn_days_ut: f64, azi_s: f64, sunra: f64, lat: f64, height_eye: f64, datm: &[f64; 4], helflag: HeliacalFlags) -> f64;
// bisection search for Sun-depression angle at which object becomes exactly visible; port of TopoArcVisionis
pub fn topo_arcus_visionis(tjd_ut: f64, dgeo: &[f64; 3], datm: &mut [f64; 4], dobs: &mut [f64; 6], helflag: HeliacalFlags, mag: f64, azi_obj: f64, alt_obj: f64, azi_sun: f64, azi_moon: f64, alt_moon: f64) -> Result<f64, Error>;
// port of swe_topo_arcus_visionis (delegate target of Ephemeris::topo_arcus_visionis)
pub fn heliacal_angle_core(magn: f64, dobs: &[f64; 6], azi_o: f64, alt_m: f64, azi_m: f64, jdn_days_ut: f64, azi_s: f64, dgeo: &[f64; 3], datm: &[f64; 4], helflag: HeliacalFlags) -> HeliacalAngleResult;
// 2-D search for optimal object-altitude/arcus-visionis pair; port of HeliacalAngle
pub fn heliacal_angle(tjd_ut: f64, dgeo: &[f64; 3], datm: &mut [f64; 4], dobs: &mut [f64; 6], helflag: HeliacalFlags, mag: f64, azi_obj: f64, azi_sun: f64, azi_moon: f64, alt_moon: f64) -> Result<HeliacalAngleResult, Error>;
// port of swe_heliacal_angle (delegate target of Ephemeris::heliacal_angle)
pub fn heliacal_pheno_ut(eph: &Ephemeris, tjd_ut: f64, dgeo: &[f64; 3], datm: &mut [f64; 4], dobs: &mut [f64; 6], object_name: &str, event: HeliacalEventType, epheflag: CalcFlags, helflag: HeliacalFlags) -> Result<HeliacalPheno, Error>;
// port of swe_heliacal_pheno_ut (delegate target of Ephemeris::heliacal_pheno_ut)
pub fn find_conjunct_sun(eph: &Ephemeris, tjd_start: f64, ipl: Body, epheflag: CalcFlags, type_event: i32) -> Result<f64, Error>;
// JD of conjunction (or opposition for acronychal events) nearest after tjd_start
pub fn get_asc_obl_with_sun(eph: &Ephemeris, tjd_start: f64, ipl: Body, starname: Option<&str>, epheflag: CalcFlags, evtyp: i32, dperiod: f64, dgeo: &[f64; 3]) -> Result<f64, Error>;
// JD where oblique-ascension difference (ipl/starname vs Sun) crosses zero
pub fn get_heliacal_day(eph: &Ephemeris, tjd: f64, dgeo: &[f64; 3], datm: &mut [f64; 4], dobs: &mut [f64; 6], object_name: &str, epheflag: CalcFlags, helflag: HeliacalFlags, type_event: i32) -> Result<f64, Error>;
// day-by-day then minute-by-minute search for the heliacal event date
pub fn get_acronychal_day(eph: &Ephemeris, tjd: f64, dgeo: &[f64; 3], datm: &mut [f64; 4], dobs: &mut [f64; 6], object_name: &str, epheflag: CalcFlags, helflag: HeliacalFlags, type_event: i32) -> Result<f64, Error>;
// iterates rise/set + dark/no-moon visibility-limit boundaries to convergence
pub fn time_optimum_visibility(eph: &Ephemeris, tjd: f64, dgeo: &[f64; 3], datm: &mut [f64; 4], dobs: &mut [f64; 6], object_name: &str, epheflag: CalcFlags, helflag: HeliacalFlags) -> Result<(f64, bool), Error>;
// hill-climb to time of maximum visibility margin; bool = uncertain due to scotopic/photopic transition
pub fn time_limit_invisible(eph: &Ephemeris, tjd: f64, dgeo: &[f64; 3], datm: &mut [f64; 4], dobs: &mut [f64; 6], object_name: &str, epheflag: CalcFlags, helflag: HeliacalFlags, direct: f64, tret: &mut f64) -> Result<bool, Error>;
// walks from tjd in direction `direct` to the invisibility boundary (written to *tret)
pub fn get_heliacal_details(eph: &Ephemeris, tday: f64, dgeo: &[f64; 3], datm: &mut [f64; 4], dobs: &mut [f64; 6], object_name: &str, epheflag: CalcFlags, helflag: HeliacalFlags, type_event: i32) -> Result<[f64; 3], Error>;
// given a day known to contain the event, returns [start_visible, optimum, end_visible]
pub fn heliacal_ut(eph: &Ephemeris, tjd_start_ut: f64, dgeo: &[f64; 3], datm: &mut [f64; 4], dobs: &mut [f64; 6], object_name: &str, event: HeliacalEventType, epheflag: CalcFlags, helflag: HeliacalFlags) -> Result<HeliacalEvent, Error>;
// top-level driver; port of swe_heliacal_ut (delegate target of Ephemeris::heliacal_ut)
```

---


