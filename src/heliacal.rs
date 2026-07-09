// SPDX-License-Identifier: AGPL-3.0-or-later
// Copyright (C) 2026 Ninth House Studios

use pyo3::prelude::*;

use crate::ephemeris::Ephemeris;
use crate::errors::to_pyerr;
use crate::flags::{CalcFlags, HeliacalFlags, RiseSetFlags, VisLimFlags};
use crate::types::Body;

// ---------------------------------------------------------------------------
// HeliacalEventType
// ---------------------------------------------------------------------------

int_enum_pyclass!(HeliacalEventType wraps swisseph::heliacal::HeliacalEventType {
    MORNING_FIRST       => MorningFirst,
    EVENING_LAST        => EveningLast,
    EVENING_FIRST       => EveningFirst,
    MORNING_LAST        => MorningLast,
    ACRONYMCHAL_RISING  => AcronymchalRising,
    ACRONYMCHAL_SETTING => AcronymchalSetting,
});

// ---------------------------------------------------------------------------
// VisLimitResult
// ---------------------------------------------------------------------------

#[pyclass(frozen, get_all, module = "swisseph_rs.heliacal")]
#[derive(Clone)]
pub struct VisLimitResult {
    pub limiting_magnitude: f64,
    pub altitude_object: f64,
    pub azimuth_object: f64,
    pub altitude_sun: f64,
    pub azimuth_sun: f64,
    pub altitude_moon: f64,
    pub azimuth_moon: f64,
    pub magnitude_object: f64,
    pub vision: VisLimFlags,
    pub below_horizon: bool,
}

#[pymethods]
impl VisLimitResult {
    fn __repr__(&self) -> String {
        format!(
            "VisLimitResult(lim_mag={:.2}, mag_obj={:.2}, below_horizon={})",
            self.limiting_magnitude, self.magnitude_object, self.below_horizon,
        )
    }
}

impl From<swisseph::heliacal::VisLimitResult> for VisLimitResult {
    fn from(r: swisseph::heliacal::VisLimitResult) -> Self {
        Self {
            limiting_magnitude: r.limiting_magnitude,
            altitude_object: r.altitude_object,
            azimuth_object: r.azimuth_object,
            altitude_sun: r.altitude_sun,
            azimuth_sun: r.azimuth_sun,
            altitude_moon: r.altitude_moon,
            azimuth_moon: r.azimuth_moon,
            magnitude_object: r.magnitude_object,
            vision: VisLimFlags(r.vision.bits()),
            below_horizon: r.below_horizon,
        }
    }
}

// ---------------------------------------------------------------------------
// HeliacalAngleResult
// ---------------------------------------------------------------------------

#[pyclass(frozen, get_all, module = "swisseph_rs.heliacal")]
#[derive(Clone)]
pub struct HeliacalAngleResult {
    pub optimal_altitude: f64,
    pub arcus_visionis: f64,
    pub sun_altitude_diff: f64,
}

#[pymethods]
impl HeliacalAngleResult {
    fn __repr__(&self) -> String {
        format!(
            "HeliacalAngleResult(opt_alt={:.4}, arcvis={:.4})",
            self.optimal_altitude, self.arcus_visionis,
        )
    }
}

impl From<swisseph::heliacal::HeliacalAngleResult> for HeliacalAngleResult {
    fn from(r: swisseph::heliacal::HeliacalAngleResult) -> Self {
        Self {
            optimal_altitude: r.optimal_altitude,
            arcus_visionis: r.arcus_visionis,
            sun_altitude_diff: r.sun_altitude_diff,
        }
    }
}

// ---------------------------------------------------------------------------
// HeliacalPheno
// ---------------------------------------------------------------------------

#[pyclass(frozen, get_all, module = "swisseph_rs.heliacal")]
#[derive(Clone)]
pub struct HeliacalPheno {
    pub tc_altitude: f64,
    pub tc_apparent_altitude: f64,
    pub gc_altitude: f64,
    pub azimuth_object: f64,
    pub tc_sun_altitude: f64,
    pub sun_azimuth: f64,
    pub tav_act: f64,
    pub arcv_act: f64,
    pub daz_act: f64,
    pub arcl_act: f64,
    pub kact: f64,
    pub min_tav: f64,
    pub t_first_vr: f64,
    pub t_best_vr: f64,
    pub t_last_vr: f64,
    pub t_best_yallop: f64,
    pub w_moon: f64,
    pub q_yallop: f64,
    pub q_crit: f64,
    pub par_o: f64,
    pub magn_o: f64,
    pub rise_o: f64,
    pub rise_s: f64,
    pub lag: f64,
    pub t_vis_vr: f64,
    pub l_moon: f64,
    pub elongation: f64,
    pub illumination: f64,
}

#[pymethods]
impl HeliacalPheno {
    fn __repr__(&self) -> String {
        format!(
            "HeliacalPheno(tc_alt={:.4}, elongation={:.4}, mag={:.2})",
            self.tc_altitude, self.elongation, self.magn_o,
        )
    }

    /// Returns the 28 fields as an array, in field-declaration order.
    fn as_array(&self) -> [f64; 28] {
        [
            self.tc_altitude,
            self.tc_apparent_altitude,
            self.gc_altitude,
            self.azimuth_object,
            self.tc_sun_altitude,
            self.sun_azimuth,
            self.tav_act,
            self.arcv_act,
            self.daz_act,
            self.arcl_act,
            self.kact,
            self.min_tav,
            self.t_first_vr,
            self.t_best_vr,
            self.t_last_vr,
            self.t_best_yallop,
            self.w_moon,
            self.q_yallop,
            self.q_crit,
            self.par_o,
            self.magn_o,
            self.rise_o,
            self.rise_s,
            self.lag,
            self.t_vis_vr,
            self.l_moon,
            self.elongation,
            self.illumination,
        ]
    }
}

impl From<swisseph::heliacal::HeliacalPheno> for HeliacalPheno {
    fn from(r: swisseph::heliacal::HeliacalPheno) -> Self {
        Self {
            tc_altitude: r.tc_altitude,
            tc_apparent_altitude: r.tc_apparent_altitude,
            gc_altitude: r.gc_altitude,
            azimuth_object: r.azimuth_object,
            tc_sun_altitude: r.tc_sun_altitude,
            sun_azimuth: r.sun_azimuth,
            tav_act: r.tav_act,
            arcv_act: r.arcv_act,
            daz_act: r.daz_act,
            arcl_act: r.arcl_act,
            kact: r.kact,
            min_tav: r.min_tav,
            t_first_vr: r.t_first_vr,
            t_best_vr: r.t_best_vr,
            t_last_vr: r.t_last_vr,
            t_best_yallop: r.t_best_yallop,
            w_moon: r.w_moon,
            q_yallop: r.q_yallop,
            q_crit: r.q_crit,
            par_o: r.par_o,
            magn_o: r.magn_o,
            rise_o: r.rise_o,
            rise_s: r.rise_s,
            lag: r.lag,
            t_vis_vr: r.t_vis_vr,
            l_moon: r.l_moon,
            elongation: r.elongation,
            illumination: r.illumination,
        }
    }
}

// ---------------------------------------------------------------------------
// HeliacalEvent
// ---------------------------------------------------------------------------

#[pyclass(frozen, get_all, module = "swisseph_rs.heliacal")]
#[derive(Clone)]
pub struct HeliacalEvent {
    pub start_visible: f64,
    pub optimum_visibility: f64,
    pub end_visible: f64,
}

#[pymethods]
impl HeliacalEvent {
    fn __repr__(&self) -> String {
        format!(
            "HeliacalEvent(start={:.6}, optimum={:.6}, end={:.6})",
            self.start_visible, self.optimum_visibility, self.end_visible,
        )
    }
}

impl From<swisseph::heliacal::HeliacalEvent> for HeliacalEvent {
    fn from(r: swisseph::heliacal::HeliacalEvent) -> Self {
        Self {
            start_visible: r.start_visible,
            optimum_visibility: r.optimum_visibility,
            end_visible: r.end_visible,
        }
    }
}

// ---------------------------------------------------------------------------
// Free functions — naming / utility
// ---------------------------------------------------------------------------

#[pyfunction]
fn object_to_body(name: &str) -> Option<crate::types::Body> {
    swisseph::heliacal::object_to_body(name).map(crate::types::Body)
}

#[pyfunction]
fn tolower_string_star(name: &str) -> String {
    swisseph::heliacal::tolower_string_star(name)
}

#[pyfunction]
fn default_heliacal_parameters(
    mut datm: [f64; 4],
    dgeo: [f64; 3],
    mut dobs: [f64; 6],
    helflag: &HeliacalFlags,
) -> ([f64; 4], [f64; 6]) {
    let rust_helflag = swisseph::HeliacalFlags::from_bits_retain(helflag.0);
    swisseph::heliacal::default_heliacal_parameters(&mut datm, &dgeo, &mut dobs, rust_helflag);
    (datm, dobs)
}

// ---------------------------------------------------------------------------
// Free functions — atmosphere / optics / brightness model
// ---------------------------------------------------------------------------

#[pyfunction]
fn tanh_manual(x: f64) -> f64 {
    swisseph::heliacal::tanh_manual(x)
}

#[pyfunction]
fn kelvin(temp: f64) -> f64 {
    swisseph::heliacal::kelvin(temp)
}

#[pyfunction]
fn topo_alt_from_app_alt(app_alt: f64, temp_e: f64, pres_e: f64) -> f64 {
    swisseph::heliacal::topo_alt_from_app_alt(app_alt, temp_e, pres_e)
}

#[pyfunction]
fn app_alt_from_topo_alt(topo_alt: f64, temp_e: f64, pres_e: f64, helflag: &HeliacalFlags) -> f64 {
    let f = swisseph::HeliacalFlags::from_bits_retain(helflag.0);
    swisseph::heliacal::app_alt_from_topo_alt(topo_alt, temp_e, pres_e, f)
}

#[pyfunction]
fn hour_angle(topo_alt: f64, topo_decl: f64, lat: f64) -> f64 {
    swisseph::heliacal::hour_angle(topo_alt, topo_decl, lat)
}

#[pyfunction]
fn distance_angle(lat_a: f64, long_a: f64, lat_b: f64, long_b: f64) -> f64 {
    swisseph::heliacal::distance_angle(lat_a, long_a, lat_b, long_b)
}

#[pyfunction]
fn temp_e_from_temp_s(temp_s: f64, height_eye: f64, lapse: f64) -> f64 {
    swisseph::heliacal::temp_e_from_temp_s(temp_s, height_eye, lapse)
}

#[pyfunction]
fn pres_e_from_pres_s(temp_s: f64, press: f64, height_eye: f64) -> f64 {
    swisseph::heliacal::pres_e_from_pres_s(temp_s, press, height_eye)
}

#[pyfunction]
fn kw(height_eye: f64, temp_s: f64, rh: f64) -> f64 {
    swisseph::heliacal::kw(height_eye, temp_s, rh)
}

#[pyfunction]
fn koz(alt_s: f64, sunra: f64, lat: f64) -> f64 {
    swisseph::heliacal::koz(alt_s, sunra, lat)
}

#[pyfunction]
fn kr(alt_s: f64, height_eye: f64) -> f64 {
    swisseph::heliacal::kr(alt_s, height_eye)
}

#[pyfunction]
#[allow(clippy::too_many_arguments)]
fn ka(alt_s: f64, sunra: f64, lat: f64, height_eye: f64, temp_s: f64, rh: f64, vr: f64) -> f64 {
    swisseph::heliacal::ka(alt_s, sunra, lat, height_eye, temp_s, rh, vr)
}

#[pyfunction]
#[allow(clippy::too_many_arguments)]
fn kt(
    alt_s: f64,
    sunra: f64,
    lat: f64,
    height_eye: f64,
    temp_s: f64,
    rh: f64,
    vr: f64,
    ext_type: i32,
) -> f64 {
    swisseph::heliacal::kt(alt_s, sunra, lat, height_eye, temp_s, rh, vr, ext_type)
}

#[pyfunction]
fn airmass(app_alt_o: f64, press: f64) -> f64 {
    swisseph::heliacal::airmass(app_alt_o, press)
}

#[pyfunction]
fn xext(scale_h: f64, zend: f64, press: f64) -> f64 {
    swisseph::heliacal::xext(scale_h, zend, press)
}

#[pyfunction]
fn xlay(scale_h: f64, zend: f64, press: f64) -> f64 {
    swisseph::heliacal::xlay(scale_h, zend, press)
}

#[pyfunction]
#[allow(clippy::too_many_arguments)]
fn deltam(
    alt_o: f64,
    alt_s: f64,
    sunra: f64,
    lat: f64,
    height_eye: f64,
    datm: [f64; 4],
    helflag: &HeliacalFlags,
) -> f64 {
    let f = swisseph::HeliacalFlags::from_bits_retain(helflag.0);
    swisseph::heliacal::deltam(alt_o, alt_s, sunra, lat, height_eye, &datm, f)
}

#[pyfunction]
fn cva(b: f64, sn: f64, helflag: &HeliacalFlags) -> f64 {
    let f = swisseph::HeliacalFlags::from_bits_retain(helflag.0);
    swisseph::heliacal::cva(b, sn, f)
}

#[pyfunction]
fn pupil_dia(age: f64, b: f64) -> f64 {
    swisseph::heliacal::pupil_dia(age, b)
}

#[pyfunction]
#[allow(clippy::too_many_arguments)]
fn optic_factor(
    bback: f64,
    k_x: f64,
    dobs: [f64; 6],
    is_moon: bool,
    type_factor: i32,
    helflag: &HeliacalFlags,
) -> f64 {
    let f = swisseph::HeliacalFlags::from_bits_retain(helflag.0);
    swisseph::heliacal::optic_factor(bback, k_x, &dobs, is_moon, type_factor, f)
}

#[pyfunction]
fn moons_brightness(dist: f64, phasemoon: f64) -> f64 {
    swisseph::heliacal::moons_brightness(dist, phasemoon)
}

#[pyfunction]
fn moon_phase(alt_m: f64, azi_m: f64, alt_s: f64, azi_s: f64) -> f64 {
    swisseph::heliacal::moon_phase(alt_m, azi_m, alt_s, azi_s)
}

#[pyfunction]
#[allow(clippy::too_many_arguments)]
fn bn(
    alt_o: f64,
    jdn_days_ut: f64,
    alt_s: f64,
    sunra: f64,
    lat: f64,
    height_eye: f64,
    datm: [f64; 4],
    helflag: &HeliacalFlags,
) -> f64 {
    let f = swisseph::HeliacalFlags::from_bits_retain(helflag.0);
    swisseph::heliacal::bn(alt_o, jdn_days_ut, alt_s, sunra, lat, height_eye, &datm, f)
}

#[pyfunction]
#[allow(clippy::too_many_arguments)]
fn bm(
    alt_o: f64,
    azi_o: f64,
    alt_m: f64,
    azi_m: f64,
    alt_s: f64,
    azi_s: f64,
    sunra: f64,
    lat: f64,
    height_eye: f64,
    datm: [f64; 4],
    helflag: &HeliacalFlags,
) -> f64 {
    let f = swisseph::HeliacalFlags::from_bits_retain(helflag.0);
    swisseph::heliacal::bm(
        alt_o, azi_o, alt_m, azi_m, alt_s, azi_s, sunra, lat, height_eye, &datm, f,
    )
}

#[pyfunction]
#[allow(clippy::too_many_arguments)]
fn btwi(
    alt_o: f64,
    azi_o: f64,
    alt_s: f64,
    azi_s: f64,
    sunra: f64,
    lat: f64,
    height_eye: f64,
    datm: [f64; 4],
    helflag: &HeliacalFlags,
) -> f64 {
    let f = swisseph::HeliacalFlags::from_bits_retain(helflag.0);
    swisseph::heliacal::btwi(alt_o, azi_o, alt_s, azi_s, sunra, lat, height_eye, &datm, f)
}

#[pyfunction]
#[allow(clippy::too_many_arguments)]
fn bday(
    alt_o: f64,
    azi_o: f64,
    alt_s: f64,
    azi_s: f64,
    sunra: f64,
    lat: f64,
    height_eye: f64,
    datm: [f64; 4],
    helflag: &HeliacalFlags,
) -> f64 {
    let f = swisseph::HeliacalFlags::from_bits_retain(helflag.0);
    swisseph::heliacal::bday(alt_o, azi_o, alt_s, azi_s, sunra, lat, height_eye, &datm, f)
}

#[pyfunction]
fn bcity(value: f64) -> f64 {
    swisseph::heliacal::bcity(value)
}

#[pyfunction]
#[allow(clippy::too_many_arguments)]
fn bsky(
    alt_o: f64,
    azi_o: f64,
    alt_m: f64,
    azi_m: f64,
    jdn_days_ut: f64,
    alt_s: f64,
    azi_s: f64,
    sunra: f64,
    lat: f64,
    height_eye: f64,
    datm: [f64; 4],
    helflag: &HeliacalFlags,
) -> f64 {
    let f = swisseph::HeliacalFlags::from_bits_retain(helflag.0);
    swisseph::heliacal::bsky(
        alt_o,
        azi_o,
        alt_m,
        azi_m,
        jdn_days_ut,
        alt_s,
        azi_s,
        sunra,
        lat,
        height_eye,
        &datm,
        f,
    )
}

#[pyfunction]
fn sun_ra(jdn_days_ut: f64) -> f64 {
    swisseph::heliacal::sun_ra(jdn_days_ut)
}

// ---------------------------------------------------------------------------
// Free functions — standalone model functions (no &Ephemeris)
// ---------------------------------------------------------------------------

#[pyfunction]
#[allow(clippy::too_many_arguments)]
fn vis_lim_magn(
    dobs: [f64; 6],
    alt_o: f64,
    azi_o: f64,
    alt_m: f64,
    azi_m: f64,
    jdn_days_ut: f64,
    alt_s: f64,
    azi_s: f64,
    sunra: f64,
    lat: f64,
    height_eye: f64,
    datm: [f64; 4],
    helflag: &HeliacalFlags,
) -> (f64, VisLimFlags) {
    let f = swisseph::HeliacalFlags::from_bits_retain(helflag.0);
    let (mag, vis) = swisseph::heliacal::vis_lim_magn(
        &dobs,
        alt_o,
        azi_o,
        alt_m,
        azi_m,
        jdn_days_ut,
        alt_s,
        azi_s,
        sunra,
        lat,
        height_eye,
        &datm,
        f,
    );
    (mag, VisLimFlags(vis.bits()))
}

#[pyfunction]
#[allow(clippy::too_many_arguments)]
fn topo_arc_visionis(
    magn: f64,
    dobs: [f64; 6],
    alt_o: f64,
    azi_o: f64,
    alt_m: f64,
    azi_m: f64,
    jdn_days_ut: f64,
    azi_s: f64,
    sunra: f64,
    lat: f64,
    height_eye: f64,
    datm: [f64; 4],
    helflag: &HeliacalFlags,
) -> f64 {
    let f = swisseph::HeliacalFlags::from_bits_retain(helflag.0);
    swisseph::heliacal::topo_arc_visionis(
        magn,
        &dobs,
        alt_o,
        azi_o,
        alt_m,
        azi_m,
        jdn_days_ut,
        azi_s,
        sunra,
        lat,
        height_eye,
        &datm,
        f,
    )
}

#[pyfunction]
#[allow(clippy::too_many_arguments)]
fn heliacal_angle_core(
    magn: f64,
    dobs: [f64; 6],
    azi_o: f64,
    alt_m: f64,
    azi_m: f64,
    jdn_days_ut: f64,
    azi_s: f64,
    dgeo: [f64; 3],
    datm: [f64; 4],
    helflag: &HeliacalFlags,
) -> HeliacalAngleResult {
    let f = swisseph::HeliacalFlags::from_bits_retain(helflag.0);
    swisseph::heliacal::heliacal_angle_core(
        magn,
        &dobs,
        azi_o,
        alt_m,
        azi_m,
        jdn_days_ut,
        azi_s,
        &dgeo,
        &datm,
        f,
    )
    .into()
}

// ---------------------------------------------------------------------------
// Free functions — Ephemeris-dependent (object geometry / rise-set / search)
// ---------------------------------------------------------------------------

#[pyfunction]
#[pyo3(text_signature = "(eph, jd_ut, dgeo, datm, object_name, angle, epheflag, helflag)")]
#[allow(clippy::too_many_arguments)]
fn object_loc(
    py: Python<'_>,
    eph: &Ephemeris,
    jd_ut: f64,
    dgeo: [f64; 3],
    datm: [f64; 4],
    object_name: &str,
    angle: i32,
    epheflag: &CalcFlags,
    helflag: &HeliacalFlags,
) -> PyResult<f64> {
    let rust_epheflag = swisseph::CalcFlags::from_bits_retain(epheflag.0);
    let rust_helflag = swisseph::HeliacalFlags::from_bits_retain(helflag.0);
    let name = object_name.to_owned();
    py.allow_threads(|| {
        swisseph::heliacal::object_loc(
            &eph.inner,
            jd_ut,
            &dgeo,
            &datm,
            &name,
            angle,
            rust_epheflag,
            rust_helflag,
        )
    })
    .map_err(|e| to_pyerr(py, e))
}

#[pyfunction]
#[pyo3(text_signature = "(eph, jd_ut, dgeo, datm, object_name, epheflag, helflag)")]
#[allow(clippy::too_many_arguments)]
fn azalt_cart(
    py: Python<'_>,
    eph: &Ephemeris,
    jd_ut: f64,
    dgeo: [f64; 3],
    datm: [f64; 4],
    object_name: &str,
    epheflag: &CalcFlags,
    helflag: &HeliacalFlags,
) -> PyResult<(f64, f64, f64, f64, f64, f64)> {
    let rust_epheflag = swisseph::CalcFlags::from_bits_retain(epheflag.0);
    let rust_helflag = swisseph::HeliacalFlags::from_bits_retain(helflag.0);
    let name = object_name.to_owned();
    py.allow_threads(|| {
        swisseph::heliacal::azalt_cart(
            &eph.inner,
            jd_ut,
            &dgeo,
            &datm,
            &name,
            rust_epheflag,
            rust_helflag,
        )
    })
    .map(|r| (r[0], r[1], r[2], r[3], r[4], r[5]))
    .map_err(|e| to_pyerr(py, e))
}

#[pyfunction]
#[pyo3(text_signature = "(eph, jd_ut, dgeo, object_name, epheflag, helflag)")]
#[allow(clippy::too_many_arguments)]
fn magnitude(
    py: Python<'_>,
    eph: &Ephemeris,
    jd_ut: f64,
    dgeo: [f64; 3],
    object_name: &str,
    epheflag: &CalcFlags,
    helflag: &HeliacalFlags,
) -> PyResult<f64> {
    let rust_epheflag = swisseph::CalcFlags::from_bits_retain(epheflag.0);
    let rust_helflag = swisseph::HeliacalFlags::from_bits_retain(helflag.0);
    let name = object_name.to_owned();
    py.allow_threads(|| {
        swisseph::heliacal::magnitude(&eph.inner, jd_ut, &dgeo, &name, rust_epheflag, rust_helflag)
    })
    .map_err(|e| to_pyerr(py, e))
}

#[pyfunction]
#[pyo3(text_signature = "(eph, tjd_start, ipl, dgeo, datm, eventflag, epheflag, helflag)")]
#[allow(clippy::too_many_arguments)]
fn calc_rise_and_set(
    py: Python<'_>,
    eph: &Ephemeris,
    tjd_start: f64,
    ipl: &Body,
    dgeo: [f64; 3],
    datm: [f64; 4],
    eventflag: &RiseSetFlags,
    epheflag: &CalcFlags,
    helflag: &HeliacalFlags,
) -> PyResult<f64> {
    let rust_ipl = ipl.0;
    let rust_eventflag = swisseph::RiseSetFlags::from_bits_retain(eventflag.0);
    let rust_epheflag = swisseph::CalcFlags::from_bits_retain(epheflag.0);
    let rust_helflag = swisseph::HeliacalFlags::from_bits_retain(helflag.0);
    py.allow_threads(|| {
        swisseph::heliacal::calc_rise_and_set(
            &eph.inner,
            tjd_start,
            rust_ipl,
            &dgeo,
            &datm,
            rust_eventflag,
            rust_epheflag,
            rust_helflag,
        )
    })
    .map_err(|e| to_pyerr(py, e))
}

#[pyfunction]
#[pyo3(text_signature = "(eph, tjd, ipl, starname, eventtype, epheflag, helflag, dgeo, datm)")]
#[allow(clippy::too_many_arguments)]
fn my_rise_trans(
    py: Python<'_>,
    eph: &Ephemeris,
    tjd: f64,
    ipl: &Body,
    starname: Option<&str>,
    eventtype: &RiseSetFlags,
    epheflag: &CalcFlags,
    helflag: &HeliacalFlags,
    dgeo: [f64; 3],
    datm: [f64; 4],
) -> PyResult<f64> {
    let rust_ipl = ipl.0;
    let rust_eventtype = swisseph::RiseSetFlags::from_bits_retain(eventtype.0);
    let rust_epheflag = swisseph::CalcFlags::from_bits_retain(epheflag.0);
    let rust_helflag = swisseph::HeliacalFlags::from_bits_retain(helflag.0);
    py.allow_threads(|| {
        swisseph::heliacal::my_rise_trans(
            &eph.inner,
            tjd,
            rust_ipl,
            starname,
            rust_eventtype,
            rust_epheflag,
            rust_helflag,
            &dgeo,
            &datm,
        )
    })
    .map_err(|e| to_pyerr(py, e))
}

#[pyfunction]
#[pyo3(
    text_signature = "(eph, jdn_days_ut, dgeo, datm, object_name, rs_event, epheflag, helflag, rim)"
)]
#[allow(clippy::too_many_arguments)]
fn rise_set(
    py: Python<'_>,
    eph: &Ephemeris,
    jdn_days_ut: f64,
    dgeo: [f64; 3],
    datm: [f64; 4],
    object_name: &str,
    rs_event: &RiseSetFlags,
    epheflag: &CalcFlags,
    helflag: &HeliacalFlags,
    rim: i32,
) -> PyResult<f64> {
    let rust_rs_event = swisseph::RiseSetFlags::from_bits_retain(rs_event.0);
    let rust_epheflag = swisseph::CalcFlags::from_bits_retain(epheflag.0);
    let rust_helflag = swisseph::HeliacalFlags::from_bits_retain(helflag.0);
    let name = object_name.to_owned();
    py.allow_threads(|| {
        swisseph::heliacal::rise_set(
            &eph.inner,
            jdn_days_ut,
            &dgeo,
            &datm,
            &name,
            rust_rs_event,
            rust_epheflag,
            rust_helflag,
            rim,
        )
    })
    .map_err(|e| to_pyerr(py, e))
}

/// Limiting visual magnitude of an object at ``tjd_ut`` (UT1).
///
/// Alias: ``swe_vis_limit_mag``
#[pyfunction]
#[pyo3(text_signature = "(eph, tjd_ut, dgeo, datm, dobs, object_name, epheflag, helflag)")]
#[allow(clippy::too_many_arguments)]
fn vis_limit_mag(
    py: Python<'_>,
    eph: &Ephemeris,
    tjd_ut: f64,
    dgeo: [f64; 3],
    datm: [f64; 4],
    dobs: [f64; 6],
    object_name: &str,
    epheflag: &CalcFlags,
    helflag: &HeliacalFlags,
) -> PyResult<VisLimitResult> {
    let rust_epheflag = swisseph::CalcFlags::from_bits_retain(epheflag.0);
    let rust_helflag = swisseph::HeliacalFlags::from_bits_retain(helflag.0);
    let mut datm = datm;
    let mut dobs = dobs;
    let name = object_name.to_owned();
    py.allow_threads(|| {
        swisseph::heliacal::vis_limit_mag(
            &eph.inner,
            tjd_ut,
            &dgeo,
            &mut datm,
            &mut dobs,
            &name,
            rust_epheflag,
            rust_helflag,
        )
    })
    .map(VisLimitResult::from)
    .map_err(|e| to_pyerr(py, e))
}

/// Topocentric arcus visionis at ``tjd_ut`` (UT1), degrees.
///
/// Alias: ``swe_topo_arcus_visionis``
#[pyfunction]
#[pyo3(
    text_signature = "(tjd_ut, dgeo, datm, dobs, helflag, mag, azi_obj, alt_obj, azi_sun, azi_moon, alt_moon)"
)]
#[allow(clippy::too_many_arguments)]
fn topo_arcus_visionis(
    py: Python<'_>,
    tjd_ut: f64,
    dgeo: [f64; 3],
    datm: [f64; 4],
    dobs: [f64; 6],
    helflag: &HeliacalFlags,
    mag: f64,
    azi_obj: f64,
    alt_obj: f64,
    azi_sun: f64,
    azi_moon: f64,
    alt_moon: f64,
) -> PyResult<f64> {
    let rust_helflag = swisseph::HeliacalFlags::from_bits_retain(helflag.0);
    let mut datm = datm;
    let mut dobs = dobs;
    swisseph::heliacal::topo_arcus_visionis(
        tjd_ut,
        &dgeo,
        &mut datm,
        &mut dobs,
        rust_helflag,
        mag,
        azi_obj,
        alt_obj,
        azi_sun,
        azi_moon,
        alt_moon,
    )
    .map_err(|e| to_pyerr(py, e))
}

/// Heliacal angle (optimal altitude / arcus visionis) at ``tjd_ut`` (UT1).
///
/// Alias: ``swe_heliacal_angle``
#[pyfunction]
#[pyo3(
    text_signature = "(tjd_ut, dgeo, datm, dobs, helflag, mag, azi_obj, azi_sun, azi_moon, alt_moon)"
)]
#[allow(clippy::too_many_arguments)]
fn heliacal_angle(
    py: Python<'_>,
    tjd_ut: f64,
    dgeo: [f64; 3],
    datm: [f64; 4],
    dobs: [f64; 6],
    helflag: &HeliacalFlags,
    mag: f64,
    azi_obj: f64,
    azi_sun: f64,
    azi_moon: f64,
    alt_moon: f64,
) -> PyResult<HeliacalAngleResult> {
    let rust_helflag = swisseph::HeliacalFlags::from_bits_retain(helflag.0);
    let mut datm = datm;
    let mut dobs = dobs;
    swisseph::heliacal::heliacal_angle(
        tjd_ut,
        &dgeo,
        &mut datm,
        &mut dobs,
        rust_helflag,
        mag,
        azi_obj,
        azi_sun,
        azi_moon,
        alt_moon,
    )
    .map(HeliacalAngleResult::from)
    .map_err(|e| to_pyerr(py, e))
}

/// Heliacal phenomena report at ``tjd_ut`` (UT1).
///
/// Alias: ``swe_heliacal_pheno_ut``
#[pyfunction]
#[pyo3(text_signature = "(eph, tjd_ut, dgeo, datm, dobs, object_name, event, epheflag, helflag)")]
#[allow(clippy::too_many_arguments)]
fn heliacal_pheno_ut(
    py: Python<'_>,
    eph: &Ephemeris,
    tjd_ut: f64,
    dgeo: [f64; 3],
    datm: [f64; 4],
    dobs: [f64; 6],
    object_name: &str,
    event: &HeliacalEventType,
    epheflag: &CalcFlags,
    helflag: &HeliacalFlags,
) -> PyResult<HeliacalPheno> {
    let rust_epheflag = swisseph::CalcFlags::from_bits_retain(epheflag.0);
    let rust_helflag = swisseph::HeliacalFlags::from_bits_retain(helflag.0);
    let rust_event = event.0;
    let mut datm = datm;
    let mut dobs = dobs;
    let name = object_name.to_owned();
    py.allow_threads(|| {
        swisseph::heliacal::heliacal_pheno_ut(
            &eph.inner,
            tjd_ut,
            &dgeo,
            &mut datm,
            &mut dobs,
            &name,
            rust_event,
            rust_epheflag,
            rust_helflag,
        )
    })
    .map(HeliacalPheno::from)
    .map_err(|e| to_pyerr(py, e))
}

#[pyfunction]
#[pyo3(text_signature = "(eph, tjd_start, ipl, epheflag, type_event)")]
fn find_conjunct_sun(
    py: Python<'_>,
    eph: &Ephemeris,
    tjd_start: f64,
    ipl: &Body,
    epheflag: &CalcFlags,
    type_event: i32,
) -> PyResult<f64> {
    let rust_ipl = ipl.0;
    let rust_epheflag = swisseph::CalcFlags::from_bits_retain(epheflag.0);
    py.allow_threads(|| {
        swisseph::heliacal::find_conjunct_sun(
            &eph.inner,
            tjd_start,
            rust_ipl,
            rust_epheflag,
            type_event,
        )
    })
    .map_err(|e| to_pyerr(py, e))
}

#[pyfunction]
#[pyo3(text_signature = "(eph, tjd_start, ipl, starname, epheflag, evtyp, dperiod, dgeo)")]
#[allow(clippy::too_many_arguments)]
fn get_asc_obl_with_sun(
    py: Python<'_>,
    eph: &Ephemeris,
    tjd_start: f64,
    ipl: &Body,
    starname: Option<&str>,
    epheflag: &CalcFlags,
    evtyp: i32,
    dperiod: f64,
    dgeo: [f64; 3],
) -> PyResult<f64> {
    let rust_ipl = ipl.0;
    let rust_epheflag = swisseph::CalcFlags::from_bits_retain(epheflag.0);
    py.allow_threads(|| {
        swisseph::heliacal::get_asc_obl_with_sun(
            &eph.inner,
            tjd_start,
            rust_ipl,
            starname,
            rust_epheflag,
            evtyp,
            dperiod,
            &dgeo,
        )
    })
    .map_err(|e| to_pyerr(py, e))
}

#[pyfunction]
#[pyo3(text_signature = "(eph, tjd, dgeo, datm, dobs, object_name, epheflag, helflag, type_event)")]
#[allow(clippy::too_many_arguments)]
fn get_heliacal_day(
    py: Python<'_>,
    eph: &Ephemeris,
    tjd: f64,
    dgeo: [f64; 3],
    datm: [f64; 4],
    dobs: [f64; 6],
    object_name: &str,
    epheflag: &CalcFlags,
    helflag: &HeliacalFlags,
    type_event: i32,
) -> PyResult<f64> {
    let rust_epheflag = swisseph::CalcFlags::from_bits_retain(epheflag.0);
    let rust_helflag = swisseph::HeliacalFlags::from_bits_retain(helflag.0);
    let mut datm = datm;
    let mut dobs = dobs;
    let name = object_name.to_owned();
    py.allow_threads(|| {
        swisseph::heliacal::get_heliacal_day(
            &eph.inner,
            tjd,
            &dgeo,
            &mut datm,
            &mut dobs,
            &name,
            rust_epheflag,
            rust_helflag,
            type_event,
        )
    })
    .map_err(|e| to_pyerr(py, e))
}

#[pyfunction]
#[pyo3(text_signature = "(eph, tjd, dgeo, datm, dobs, object_name, epheflag, helflag, type_event)")]
#[allow(clippy::too_many_arguments)]
fn get_acronychal_day(
    py: Python<'_>,
    eph: &Ephemeris,
    tjd: f64,
    dgeo: [f64; 3],
    datm: [f64; 4],
    dobs: [f64; 6],
    object_name: &str,
    epheflag: &CalcFlags,
    helflag: &HeliacalFlags,
    type_event: i32,
) -> PyResult<f64> {
    let rust_epheflag = swisseph::CalcFlags::from_bits_retain(epheflag.0);
    let rust_helflag = swisseph::HeliacalFlags::from_bits_retain(helflag.0);
    let mut datm = datm;
    let mut dobs = dobs;
    let name = object_name.to_owned();
    py.allow_threads(|| {
        swisseph::heliacal::get_acronychal_day(
            &eph.inner,
            tjd,
            &dgeo,
            &mut datm,
            &mut dobs,
            &name,
            rust_epheflag,
            rust_helflag,
            type_event,
        )
    })
    .map_err(|e| to_pyerr(py, e))
}

#[pyfunction]
#[pyo3(text_signature = "(eph, tjd, dgeo, datm, dobs, object_name, epheflag, helflag)")]
#[allow(clippy::too_many_arguments)]
fn time_optimum_visibility(
    py: Python<'_>,
    eph: &Ephemeris,
    tjd: f64,
    dgeo: [f64; 3],
    datm: [f64; 4],
    dobs: [f64; 6],
    object_name: &str,
    epheflag: &CalcFlags,
    helflag: &HeliacalFlags,
) -> PyResult<(f64, bool)> {
    let rust_epheflag = swisseph::CalcFlags::from_bits_retain(epheflag.0);
    let rust_helflag = swisseph::HeliacalFlags::from_bits_retain(helflag.0);
    let mut datm = datm;
    let mut dobs = dobs;
    let name = object_name.to_owned();
    py.allow_threads(|| {
        swisseph::heliacal::time_optimum_visibility(
            &eph.inner,
            tjd,
            &dgeo,
            &mut datm,
            &mut dobs,
            &name,
            rust_epheflag,
            rust_helflag,
        )
    })
    .map_err(|e| to_pyerr(py, e))
}

/// Returns ``(uncertain, tret)`` — the boundary time beyond which the object
/// becomes invisible, and whether the result is uncertain due to a
/// scotopic/photopic vision-mode transition.
#[pyfunction]
#[pyo3(text_signature = "(eph, tjd, dgeo, datm, dobs, object_name, epheflag, helflag, direct)")]
#[allow(clippy::too_many_arguments)]
fn time_limit_invisible(
    py: Python<'_>,
    eph: &Ephemeris,
    tjd: f64,
    dgeo: [f64; 3],
    datm: [f64; 4],
    dobs: [f64; 6],
    object_name: &str,
    epheflag: &CalcFlags,
    helflag: &HeliacalFlags,
    direct: f64,
) -> PyResult<(bool, f64)> {
    let rust_epheflag = swisseph::CalcFlags::from_bits_retain(epheflag.0);
    let rust_helflag = swisseph::HeliacalFlags::from_bits_retain(helflag.0);
    let mut datm = datm;
    let mut dobs = dobs;
    let name = object_name.to_owned();
    let mut tret = 0.0_f64;
    py.allow_threads(|| {
        swisseph::heliacal::time_limit_invisible(
            &eph.inner,
            tjd,
            &dgeo,
            &mut datm,
            &mut dobs,
            &name,
            rust_epheflag,
            rust_helflag,
            direct,
            &mut tret,
        )
    })
    .map(|uncertain| (uncertain, tret))
    .map_err(|e| to_pyerr(py, e))
}

#[pyfunction]
#[pyo3(
    text_signature = "(eph, tday, dgeo, datm, dobs, object_name, epheflag, helflag, type_event)"
)]
#[allow(clippy::too_many_arguments)]
fn get_heliacal_details(
    py: Python<'_>,
    eph: &Ephemeris,
    tday: f64,
    dgeo: [f64; 3],
    datm: [f64; 4],
    dobs: [f64; 6],
    object_name: &str,
    epheflag: &CalcFlags,
    helflag: &HeliacalFlags,
    type_event: i32,
) -> PyResult<(f64, f64, f64)> {
    let rust_epheflag = swisseph::CalcFlags::from_bits_retain(epheflag.0);
    let rust_helflag = swisseph::HeliacalFlags::from_bits_retain(helflag.0);
    let mut datm = datm;
    let mut dobs = dobs;
    let name = object_name.to_owned();
    py.allow_threads(|| {
        swisseph::heliacal::get_heliacal_details(
            &eph.inner,
            tday,
            &dgeo,
            &mut datm,
            &mut dobs,
            &name,
            rust_epheflag,
            rust_helflag,
            type_event,
        )
    })
    .map(|r| (r[0], r[1], r[2]))
    .map_err(|e| to_pyerr(py, e))
}

/// Finds the next heliacal event after ``tjd_start_ut`` (UT1).
///
/// Alias: ``swe_heliacal_ut``
#[pyfunction]
#[pyo3(
    text_signature = "(eph, tjd_start_ut, dgeo, datm, dobs, object_name, event, epheflag, helflag)"
)]
#[allow(clippy::too_many_arguments)]
fn heliacal_ut(
    py: Python<'_>,
    eph: &Ephemeris,
    tjd_start_ut: f64,
    dgeo: [f64; 3],
    datm: [f64; 4],
    dobs: [f64; 6],
    object_name: &str,
    event: &HeliacalEventType,
    epheflag: &CalcFlags,
    helflag: &HeliacalFlags,
) -> PyResult<HeliacalEvent> {
    let rust_epheflag = swisseph::CalcFlags::from_bits_retain(epheflag.0);
    let rust_helflag = swisseph::HeliacalFlags::from_bits_retain(helflag.0);
    let rust_event = event.0;
    let mut datm = datm;
    let mut dobs = dobs;
    let name = object_name.to_owned();
    py.allow_threads(|| {
        swisseph::heliacal::heliacal_ut(
            &eph.inner,
            tjd_start_ut,
            &dgeo,
            &mut datm,
            &mut dobs,
            &name,
            rust_event,
            rust_epheflag,
            rust_helflag,
        )
    })
    .map(HeliacalEvent::from)
    .map_err(|e| to_pyerr(py, e))
}

// ---------------------------------------------------------------------------
// Module registration
// ---------------------------------------------------------------------------

pub fn register(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_class::<HeliacalEventType>()?;
    m.add_class::<VisLimitResult>()?;
    m.add_class::<HeliacalAngleResult>()?;
    m.add_class::<HeliacalPheno>()?;
    m.add_class::<HeliacalEvent>()?;
    m.add_function(wrap_pyfunction!(object_to_body, m)?)?;
    m.add_function(wrap_pyfunction!(tolower_string_star, m)?)?;
    m.add_function(wrap_pyfunction!(default_heliacal_parameters, m)?)?;
    m.add_function(wrap_pyfunction!(tanh_manual, m)?)?;
    m.add_function(wrap_pyfunction!(kelvin, m)?)?;
    m.add_function(wrap_pyfunction!(topo_alt_from_app_alt, m)?)?;
    m.add_function(wrap_pyfunction!(app_alt_from_topo_alt, m)?)?;
    m.add_function(wrap_pyfunction!(hour_angle, m)?)?;
    m.add_function(wrap_pyfunction!(distance_angle, m)?)?;
    m.add_function(wrap_pyfunction!(temp_e_from_temp_s, m)?)?;
    m.add_function(wrap_pyfunction!(pres_e_from_pres_s, m)?)?;
    m.add_function(wrap_pyfunction!(kw, m)?)?;
    m.add_function(wrap_pyfunction!(koz, m)?)?;
    m.add_function(wrap_pyfunction!(kr, m)?)?;
    m.add_function(wrap_pyfunction!(ka, m)?)?;
    m.add_function(wrap_pyfunction!(kt, m)?)?;
    m.add_function(wrap_pyfunction!(airmass, m)?)?;
    m.add_function(wrap_pyfunction!(xext, m)?)?;
    m.add_function(wrap_pyfunction!(xlay, m)?)?;
    m.add_function(wrap_pyfunction!(deltam, m)?)?;
    m.add_function(wrap_pyfunction!(cva, m)?)?;
    m.add_function(wrap_pyfunction!(pupil_dia, m)?)?;
    m.add_function(wrap_pyfunction!(optic_factor, m)?)?;
    m.add_function(wrap_pyfunction!(moons_brightness, m)?)?;
    m.add_function(wrap_pyfunction!(moon_phase, m)?)?;
    m.add_function(wrap_pyfunction!(bn, m)?)?;
    m.add_function(wrap_pyfunction!(bm, m)?)?;
    m.add_function(wrap_pyfunction!(btwi, m)?)?;
    m.add_function(wrap_pyfunction!(bday, m)?)?;
    m.add_function(wrap_pyfunction!(bcity, m)?)?;
    m.add_function(wrap_pyfunction!(bsky, m)?)?;
    m.add_function(wrap_pyfunction!(sun_ra, m)?)?;
    m.add_function(wrap_pyfunction!(vis_lim_magn, m)?)?;
    m.add_function(wrap_pyfunction!(topo_arc_visionis, m)?)?;
    m.add_function(wrap_pyfunction!(heliacal_angle_core, m)?)?;
    m.add_function(wrap_pyfunction!(object_loc, m)?)?;
    m.add_function(wrap_pyfunction!(azalt_cart, m)?)?;
    m.add_function(wrap_pyfunction!(magnitude, m)?)?;
    m.add_function(wrap_pyfunction!(calc_rise_and_set, m)?)?;
    m.add_function(wrap_pyfunction!(my_rise_trans, m)?)?;
    m.add_function(wrap_pyfunction!(rise_set, m)?)?;
    m.add_function(wrap_pyfunction!(vis_limit_mag, m)?)?;
    m.add_function(wrap_pyfunction!(topo_arcus_visionis, m)?)?;
    m.add_function(wrap_pyfunction!(heliacal_angle, m)?)?;
    m.add_function(wrap_pyfunction!(heliacal_pheno_ut, m)?)?;
    m.add_function(wrap_pyfunction!(find_conjunct_sun, m)?)?;
    m.add_function(wrap_pyfunction!(get_asc_obl_with_sun, m)?)?;
    m.add_function(wrap_pyfunction!(get_heliacal_day, m)?)?;
    m.add_function(wrap_pyfunction!(get_acronychal_day, m)?)?;
    m.add_function(wrap_pyfunction!(time_optimum_visibility, m)?)?;
    m.add_function(wrap_pyfunction!(time_limit_invisible, m)?)?;
    m.add_function(wrap_pyfunction!(get_heliacal_details, m)?)?;
    m.add_function(wrap_pyfunction!(heliacal_ut, m)?)?;
    Ok(())
}
