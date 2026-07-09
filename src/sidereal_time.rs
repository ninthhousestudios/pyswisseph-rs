// SPDX-License-Identifier: AGPL-3.0-or-later
// Copyright (C) 2026 Ninth House Studios

use pyo3::prelude::*;

use crate::config::EphemerisConfig;

/// Greenwich Apparent Sidereal Time from pre-computed obliquity and nutation.
///
/// ``eps`` = true obliquity (degrees), ``nut`` = dpsi (degrees).
/// Returns hours in [0, 24).
///
/// Alias: ``swe_sidtime0``
#[pyfunction]
#[pyo3(text_signature = "(tjd_ut, eps, nut, config)")]
fn sidereal_time0(tjd_ut: f64, eps: f64, nut: f64, config: &EphemerisConfig) -> f64 {
    let rust_config: swisseph::config::EphemerisConfig = config.into();
    swisseph::sidereal_time::sidereal_time0(tjd_ut, eps, nut, &rust_config)
}

/// Greenwich Apparent Sidereal Time with automatic obliquity/nutation.
///
/// Returns hours in [0, 24).
///
/// Alias: ``swe_sidtime``
#[pyfunction]
#[pyo3(text_signature = "(tjd_ut, config)")]
fn sidereal_time(tjd_ut: f64, config: &EphemerisConfig) -> f64 {
    let rust_config: swisseph::config::EphemerisConfig = config.into();
    swisseph::sidereal_time::sidereal_time(tjd_ut, &rust_config)
}

// ---------------------------------------------------------------------------
// Module registration
// ---------------------------------------------------------------------------

pub fn register(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(sidereal_time0, m)?)?;
    m.add_function(wrap_pyfunction!(sidereal_time, m)?)?;
    Ok(())
}
