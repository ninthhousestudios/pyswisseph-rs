// SPDX-License-Identifier: AGPL-3.0-or-later
// Copyright (C) 2026 Ninth House Studios

use pyo3::prelude::*;

use crate::config::{AstroModels, EphemerisConfig};
use crate::errors::to_pyerr;
use crate::flags::CalcFlags;

// ---------------------------------------------------------------------------
// Free functions
// ---------------------------------------------------------------------------

/// Core ayanamsa computation (no nutation).
///
/// Alias: ``swi_get_ayanamsa_ex``
#[pyfunction]
#[pyo3(text_signature = "(config, jd_tt, flags, models)")]
fn get_ayanamsa_ex(
    py: Python<'_>,
    config: &EphemerisConfig,
    jd_tt: f64,
    flags: &CalcFlags,
    models: &AstroModels,
) -> PyResult<f64> {
    let rust_config: swisseph::config::EphemerisConfig = config.into();
    let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
    let rust_models: swisseph::types::AstroModels = models.into();
    swisseph::ayanamsa::get_ayanamsa_ex(&rust_config, jd_tt, rust_flags, &rust_models)
        .map_err(|e| to_pyerr(py, e))
}

/// Precession-model correction; 0 when not applicable.
#[pyfunction]
#[pyo3(text_signature = "(config, flags, models)")]
fn get_aya_correction(config: &EphemerisConfig, flags: &CalcFlags, models: &AstroModels) -> f64 {
    let rust_config: swisseph::config::EphemerisConfig = config.into();
    let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
    let rust_models: swisseph::types::AstroModels = models.into();
    swisseph::ayanamsa::get_aya_correction(&rust_config, rust_flags, &rust_models)
}

/// Public ayanamsa with nutation added (unless NONUT).
///
/// Alias: ``swe_get_ayanamsa_ex``
#[pyfunction]
#[pyo3(text_signature = "(config, jd_tt, flags, models)")]
fn get_ayanamsa_ex_nut(
    py: Python<'_>,
    config: &EphemerisConfig,
    jd_tt: f64,
    flags: &CalcFlags,
    models: &AstroModels,
) -> PyResult<f64> {
    let rust_config: swisseph::config::EphemerisConfig = config.into();
    let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
    let rust_models: swisseph::types::AstroModels = models.into();
    swisseph::ayanamsa::get_ayanamsa_ex_nut(&rust_config, jd_tt, rust_flags, &rust_models)
        .map_err(|e| to_pyerr(py, e))
}

/// Ayanamsa with speed: ``[ayanamsa_deg, speed_deg_per_day]``.
///
/// Alias: ``swi_get_ayanamsa_with_speed``
#[pyfunction]
#[pyo3(text_signature = "(config, jd_tt, flags, models)")]
fn get_ayanamsa_with_speed(
    py: Python<'_>,
    config: &EphemerisConfig,
    jd_tt: f64,
    flags: &CalcFlags,
    models: &AstroModels,
) -> PyResult<(f64, f64)> {
    let rust_config: swisseph::config::EphemerisConfig = config.into();
    let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
    let rust_models: swisseph::types::AstroModels = models.into();
    swisseph::ayanamsa::get_ayanamsa_with_speed(&rust_config, jd_tt, rust_flags, &rust_models)
        .map(|[a, s]| (a, s))
        .map_err(|e| to_pyerr(py, e))
}

// ---------------------------------------------------------------------------
// Module registration
// ---------------------------------------------------------------------------

pub fn register(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(get_ayanamsa_ex, m)?)?;
    m.add_function(wrap_pyfunction!(get_aya_correction, m)?)?;
    m.add_function(wrap_pyfunction!(get_ayanamsa_ex_nut, m)?)?;
    m.add_function(wrap_pyfunction!(get_ayanamsa_with_speed, m)?)?;
    Ok(())
}
