// SPDX-License-Identifier: AGPL-3.0-or-later
// Copyright (C) 2026 Ninth House Studios

use pyo3::prelude::*;

use crate::ephemeris::Ephemeris;
use crate::errors::to_pyerr;
use crate::flags::CalcFlags;
use crate::types::Body;

// ---------------------------------------------------------------------------
// MoonCrossing
// ---------------------------------------------------------------------------

#[pyclass(frozen, get_all, module = "swisseph_rs.crossings")]
#[derive(Clone)]
pub struct MoonCrossing {
    pub jd: f64,
    pub longitude: f64,
    pub latitude: f64,
}

#[pymethods]
impl MoonCrossing {
    fn __repr__(&self) -> String {
        format!(
            "MoonCrossing(jd={:.6}, longitude={:.6}, latitude={:.6})",
            self.jd, self.longitude, self.latitude,
        )
    }
}

impl From<swisseph::crossings::MoonCrossing> for MoonCrossing {
    fn from(r: swisseph::crossings::MoonCrossing) -> Self {
        Self {
            jd: r.jd,
            longitude: r.longitude,
            latitude: r.latitude,
        }
    }
}

// ---------------------------------------------------------------------------
// Free functions
// ---------------------------------------------------------------------------

#[pyfunction]
#[pyo3(text_signature = "(eph, x2cross, jd_et, flags)")]
fn solcross(
    py: Python<'_>,
    eph: &Ephemeris,
    x2cross: f64,
    jd_et: f64,
    flags: &CalcFlags,
) -> PyResult<f64> {
    let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
    py.allow_threads(|| swisseph::crossings::solcross(&eph.inner, x2cross, jd_et, rust_flags))
        .map_err(|e| to_pyerr(py, e))
}

#[pyfunction]
#[pyo3(text_signature = "(eph, x2cross, jd_ut, flags)")]
fn solcross_ut(
    py: Python<'_>,
    eph: &Ephemeris,
    x2cross: f64,
    jd_ut: f64,
    flags: &CalcFlags,
) -> PyResult<f64> {
    let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
    py.allow_threads(|| swisseph::crossings::solcross_ut(&eph.inner, x2cross, jd_ut, rust_flags))
        .map_err(|e| to_pyerr(py, e))
}

#[pyfunction]
#[pyo3(text_signature = "(eph, x2cross, jd_et, flags)")]
fn mooncross(
    py: Python<'_>,
    eph: &Ephemeris,
    x2cross: f64,
    jd_et: f64,
    flags: &CalcFlags,
) -> PyResult<f64> {
    let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
    py.allow_threads(|| swisseph::crossings::mooncross(&eph.inner, x2cross, jd_et, rust_flags))
        .map_err(|e| to_pyerr(py, e))
}

#[pyfunction]
#[pyo3(text_signature = "(eph, x2cross, jd_ut, flags)")]
fn mooncross_ut(
    py: Python<'_>,
    eph: &Ephemeris,
    x2cross: f64,
    jd_ut: f64,
    flags: &CalcFlags,
) -> PyResult<f64> {
    let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
    py.allow_threads(|| swisseph::crossings::mooncross_ut(&eph.inner, x2cross, jd_ut, rust_flags))
        .map_err(|e| to_pyerr(py, e))
}

#[pyfunction]
#[pyo3(text_signature = "(eph, jd_et, flags)")]
fn mooncross_node(
    py: Python<'_>,
    eph: &Ephemeris,
    jd_et: f64,
    flags: &CalcFlags,
) -> PyResult<MoonCrossing> {
    let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
    py.allow_threads(|| swisseph::crossings::mooncross_node(&eph.inner, jd_et, rust_flags))
        .map(MoonCrossing::from)
        .map_err(|e| to_pyerr(py, e))
}

#[pyfunction]
#[pyo3(text_signature = "(eph, jd_ut, flags)")]
fn mooncross_node_ut(
    py: Python<'_>,
    eph: &Ephemeris,
    jd_ut: f64,
    flags: &CalcFlags,
) -> PyResult<MoonCrossing> {
    let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
    py.allow_threads(|| swisseph::crossings::mooncross_node_ut(&eph.inner, jd_ut, rust_flags))
        .map(MoonCrossing::from)
        .map_err(|e| to_pyerr(py, e))
}

#[pyfunction]
#[pyo3(text_signature = "(eph, body, x2cross, jd_et, flags, dir)")]
fn helio_cross(
    py: Python<'_>,
    eph: &Ephemeris,
    body: &Body,
    x2cross: f64,
    jd_et: f64,
    flags: &CalcFlags,
    dir: i32,
) -> PyResult<f64> {
    let rust_body = body.0;
    let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
    py.allow_threads(|| {
        swisseph::crossings::helio_cross(&eph.inner, rust_body, x2cross, jd_et, rust_flags, dir)
    })
    .map_err(|e| to_pyerr(py, e))
}

#[pyfunction]
#[pyo3(text_signature = "(eph, body, x2cross, jd_ut, flags, dir)")]
fn helio_cross_ut(
    py: Python<'_>,
    eph: &Ephemeris,
    body: &Body,
    x2cross: f64,
    jd_ut: f64,
    flags: &CalcFlags,
    dir: i32,
) -> PyResult<f64> {
    let rust_body = body.0;
    let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
    py.allow_threads(|| {
        swisseph::crossings::helio_cross_ut(&eph.inner, rust_body, x2cross, jd_ut, rust_flags, dir)
    })
    .map_err(|e| to_pyerr(py, e))
}

// ---------------------------------------------------------------------------
// Module registration
// ---------------------------------------------------------------------------

pub fn register(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_class::<MoonCrossing>()?;
    m.add_function(wrap_pyfunction!(solcross, m)?)?;
    m.add_function(wrap_pyfunction!(solcross_ut, m)?)?;
    m.add_function(wrap_pyfunction!(mooncross, m)?)?;
    m.add_function(wrap_pyfunction!(mooncross_ut, m)?)?;
    m.add_function(wrap_pyfunction!(mooncross_node, m)?)?;
    m.add_function(wrap_pyfunction!(mooncross_node_ut, m)?)?;
    m.add_function(wrap_pyfunction!(helio_cross, m)?)?;
    m.add_function(wrap_pyfunction!(helio_cross_ut, m)?)?;
    Ok(())
}
