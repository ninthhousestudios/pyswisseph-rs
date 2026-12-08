// SPDX-License-Identifier: AGPL-3.0-or-later
// Copyright (C) 2026 Ninth House Studios

use pyo3::prelude::*;
use pyo3::types::PyTuple;

use crate::flags::SplitDegFlags;
use crate::types::{DegreeParts, SiderealMode};

// ---------------------------------------------------------------------------
// Normalization / difference / midpoint
// ---------------------------------------------------------------------------

#[pyfunction]
fn normalize_degrees(x: f64) -> f64 {
    swisseph::math::normalize_degrees(x)
}

#[pyfunction]
fn normalize_radians(x: f64) -> f64 {
    swisseph::math::normalize_radians(x)
}

#[pyfunction]
fn mod_2pi(x: f64) -> f64 {
    swisseph::math::mod_2pi(x)
}

#[pyfunction]
fn mods3600(x: f64) -> f64 {
    swisseph::math::mods3600(x)
}

#[pyfunction]
fn diff_degrees_norm(p1: f64, p2: f64) -> f64 {
    swisseph::math::diff_degrees_norm(p1, p2)
}

#[pyfunction]
fn diff_degrees(p1: f64, p2: f64) -> f64 {
    swisseph::math::diff_degrees(p1, p2)
}

#[pyfunction]
fn diff_radians(p1: f64, p2: f64) -> f64 {
    swisseph::math::diff_radians(p1, p2)
}

#[pyfunction]
fn midpoint_degrees(x1: f64, x0: f64) -> f64 {
    swisseph::math::midpoint_degrees(x1, x0)
}

#[pyfunction]
fn midpoint_radians(x1: f64, x0: f64) -> f64 {
    swisseph::math::midpoint_radians(x1, x0)
}

// ---------------------------------------------------------------------------
// Centisecond helpers
// ---------------------------------------------------------------------------

#[pyfunction]
fn csnorm(p: i32) -> i32 {
    swisseph::math::csnorm(p)
}

#[pyfunction]
fn difcsn(p1: i32, p2: i32) -> i32 {
    swisseph::math::difcsn(p1, p2)
}

#[pyfunction]
fn difcs2n(p1: i32, p2: i32) -> i32 {
    swisseph::math::difcs2n(p1, p2)
}

#[pyfunction]
fn d2l(x: f64) -> i32 {
    swisseph::math::d2l(x)
}

// ---------------------------------------------------------------------------
// Chebyshev / polynomial
// ---------------------------------------------------------------------------

#[pyfunction]
fn chebyshev_eval(x: f64, coeffs: Vec<f64>) -> f64 {
    swisseph::math::chebyshev_eval(x, &coeffs)
}

#[pyfunction]
fn chebyshev_deriv(x: f64, coeffs: Vec<f64>) -> f64 {
    swisseph::math::chebyshev_deriv(x, &coeffs)
}

#[pyfunction]
fn poly_eval(coeffs: Vec<f64>, x: f64) -> f64 {
    swisseph::math::poly_eval(&coeffs, x)
}

// ---------------------------------------------------------------------------
// Vector / coordinate transforms
// ---------------------------------------------------------------------------

#[pyfunction]
fn cross_prod(a: [f64; 3], b: [f64; 3]) -> (f64, f64, f64) {
    let r = swisseph::math::cross_prod(a, b);
    (r[0], r[1], r[2])
}

#[pyfunction]
fn dot_prod_unit(x: [f64; 3], y: [f64; 3]) -> f64 {
    swisseph::math::dot_prod_unit(x, y)
}

#[pyfunction]
fn rotate_x(pos: [f64; 3], eps: f64) -> (f64, f64, f64) {
    let r = swisseph::math::rotate_x(pos, eps);
    (r[0], r[1], r[2])
}

#[pyfunction]
fn rotate_x_sincos(pos: [f64; 3], sineps: f64, coseps: f64) -> (f64, f64, f64) {
    let r = swisseph::math::rotate_x_sincos(pos, sineps, coseps);
    (r[0], r[1], r[2])
}

#[pyfunction]
fn cartesian_to_polar(x: [f64; 3]) -> (f64, f64, f64) {
    let r = swisseph::math::cartesian_to_polar(x);
    (r[0], r[1], r[2])
}

#[pyfunction]
fn polar_to_cartesian(l: [f64; 3]) -> (f64, f64, f64) {
    let r = swisseph::math::polar_to_cartesian(l);
    (r[0], r[1], r[2])
}

#[pyfunction]
fn cartesian_to_polar_with_speed(x: [f64; 6]) -> (f64, f64, f64, f64, f64, f64) {
    let r = swisseph::math::cartesian_to_polar_with_speed(x);
    (r[0], r[1], r[2], r[3], r[4], r[5])
}

#[pyfunction]
fn polar_to_cartesian_with_speed(l: [f64; 6]) -> (f64, f64, f64, f64, f64, f64) {
    let r = swisseph::math::polar_to_cartesian_with_speed(l);
    (r[0], r[1], r[2], r[3], r[4], r[5])
}

#[pyfunction]
fn cotrans(xpo: [f64; 3], eps: f64) -> (f64, f64, f64) {
    let r = swisseph::math::cotrans(xpo, eps);
    (r[0], r[1], r[2])
}

#[pyfunction]
fn cotrans_with_speed(xpo: [f64; 6], eps: f64) -> (f64, f64, f64, f64, f64, f64) {
    let r = swisseph::math::cotrans_with_speed(xpo, eps);
    (r[0], r[1], r[2], r[3], r[4], r[5])
}

// ---------------------------------------------------------------------------
// split_degrees
// ---------------------------------------------------------------------------

/// Decompose a degree value into sign/degrees/minutes/seconds.
///
/// Alias: ``swe_split_deg``
#[pyfunction]
#[pyo3(text_signature = "(ddeg, flags)")]
fn split_degrees(ddeg: f64, flags: &SplitDegFlags) -> DegreeParts {
    let rust_flags = swisseph::flags::SplitDegFlags::from_bits_retain(flags.0);
    swisseph::math::split_degrees(ddeg, rust_flags).into()
}

/// ``split_degrees`` with an explicit sidereal mode (C ``swe_split_deg`` reads
/// it from global state). Only ``SplitDegFlags.NAKSHATRA`` depends on it: the
/// Sheoran bit test (``TrueSheoran``, and ``User`` via a C quirk) shifts the
/// input by 3°20'. ``None`` is C's never-set default.
#[pyfunction]
#[pyo3(signature = (ddeg, flags, sidereal_mode))]
fn split_degrees_for_mode(
    ddeg: f64,
    flags: &SplitDegFlags,
    sidereal_mode: Option<SiderealMode>,
) -> DegreeParts {
    let rust_flags = swisseph::flags::SplitDegFlags::from_bits_retain(flags.0);
    swisseph::math::split_degrees_for_mode(ddeg, rust_flags, sidereal_mode.map(|m| m.0)).into()
}

// ---------------------------------------------------------------------------
// Extremum / root finding
// ---------------------------------------------------------------------------

#[pyfunction]
fn find_maximum(y00: f64, y11: f64, y2: f64, dx: f64) -> (f64, f64) {
    swisseph::math::find_maximum(y00, y11, y2, dx)
}

#[pyfunction]
fn find_zero(y00: f64, y11: f64, y2: f64, dx: f64) -> Option<(f64, f64)> {
    swisseph::math::find_zero(y00, y11, y2, dx)
}

// ---------------------------------------------------------------------------
// Misc
// ---------------------------------------------------------------------------

#[pyfunction]
fn armc_to_mc(armc_deg: f64, eps_deg: f64) -> f64 {
    swisseph::math::armc_to_mc(armc_deg, eps_deg)
}

#[pyfunction]
fn owen_t0_icof(jd: f64) -> (f64, usize) {
    swisseph::math::owen_t0_icof(jd)
}

#[pyfunction]
fn owen_chebyshev_basis(jd: f64) -> (usize, [f64; 10]) {
    swisseph::math::owen_chebyshev_basis(jd)
}

// ---------------------------------------------------------------------------
// Module registration
// ---------------------------------------------------------------------------

pub fn register(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(normalize_degrees, m)?)?;
    m.add_function(wrap_pyfunction!(normalize_radians, m)?)?;
    m.add_function(wrap_pyfunction!(mod_2pi, m)?)?;
    m.add_function(wrap_pyfunction!(mods3600, m)?)?;
    m.add_function(wrap_pyfunction!(diff_degrees_norm, m)?)?;
    m.add_function(wrap_pyfunction!(diff_degrees, m)?)?;
    m.add_function(wrap_pyfunction!(diff_radians, m)?)?;
    m.add_function(wrap_pyfunction!(midpoint_degrees, m)?)?;
    m.add_function(wrap_pyfunction!(midpoint_radians, m)?)?;
    m.add_function(wrap_pyfunction!(csnorm, m)?)?;
    m.add_function(wrap_pyfunction!(difcsn, m)?)?;
    m.add_function(wrap_pyfunction!(difcs2n, m)?)?;
    m.add_function(wrap_pyfunction!(d2l, m)?)?;
    m.add_function(wrap_pyfunction!(chebyshev_eval, m)?)?;
    m.add_function(wrap_pyfunction!(chebyshev_deriv, m)?)?;
    m.add_function(wrap_pyfunction!(poly_eval, m)?)?;
    m.add_function(wrap_pyfunction!(cross_prod, m)?)?;
    m.add_function(wrap_pyfunction!(dot_prod_unit, m)?)?;
    m.add_function(wrap_pyfunction!(rotate_x, m)?)?;
    m.add_function(wrap_pyfunction!(rotate_x_sincos, m)?)?;
    m.add_function(wrap_pyfunction!(cartesian_to_polar, m)?)?;
    m.add_function(wrap_pyfunction!(polar_to_cartesian, m)?)?;
    m.add_function(wrap_pyfunction!(cartesian_to_polar_with_speed, m)?)?;
    m.add_function(wrap_pyfunction!(polar_to_cartesian_with_speed, m)?)?;
    m.add_function(wrap_pyfunction!(cotrans, m)?)?;
    m.add_function(wrap_pyfunction!(cotrans_with_speed, m)?)?;
    m.add_function(wrap_pyfunction!(split_degrees, m)?)?;
    m.add_function(wrap_pyfunction!(split_degrees_for_mode, m)?)?;
    m.add_function(wrap_pyfunction!(find_maximum, m)?)?;
    m.add_function(wrap_pyfunction!(find_zero, m)?)?;
    m.add_function(wrap_pyfunction!(armc_to_mc, m)?)?;
    m.add_function(wrap_pyfunction!(owen_t0_icof, m)?)?;
    m.add_function(wrap_pyfunction!(owen_chebyshev_basis, m)?)?;
    let owen_t0s = PyTuple::new(m.py(), swisseph::math::OWEN_T0S)?;
    m.add("OWEN_T0S", owen_t0s)?;
    Ok(())
}
