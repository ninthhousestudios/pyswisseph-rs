// SPDX-License-Identifier: AGPL-3.0-or-later
// Copyright (C) 2026 Ninth House Studios

use pyo3::prelude::*;

use crate::types::{AzAltDir, HorDir, RefracDir};

// ---------------------------------------------------------------------------
// Free functions
// ---------------------------------------------------------------------------

/// Atmospheric refraction: true↔apparent altitude (sea-level, no dip).
///
/// Alias: ``swe_refrac``
#[pyfunction]
#[pyo3(text_signature = "(inalt, atpress, attemp, dir)")]
fn refrac(inalt: f64, atpress: f64, attemp: f64, dir: &RefracDir) -> f64 {
    swisseph::azalt::refrac(inalt, atpress, attemp, dir.0)
}

/// Extended refraction with dip and lapse rate.
///
/// Returns ``(result, true_alt, apparent_alt, refraction, horizon_dip)``.
///
/// Alias: ``swe_refrac_extended``
#[pyfunction]
#[pyo3(text_signature = "(inalt, geoalt, atpress, attemp, lapse_rate, dir)")]
fn refrac_extended(
    inalt: f64,
    geoalt: f64,
    atpress: f64,
    attemp: f64,
    lapse_rate: f64,
    dir: &RefracDir,
) -> (f64, f64, f64, f64, f64) {
    let mut dret = [0.0f64; 4];
    let result = swisseph::azalt::refrac_extended(
        inalt, geoalt, atpress, attemp, lapse_rate, dir.0, &mut dret,
    );
    (result, dret[0], dret[1], dret[2], dret[3])
}

/// Ecliptic/equatorial → horizontal coordinate conversion (pure geometry).
///
/// Returns ``(azimuth, true_alt, apparent_alt)`` in degrees.
///
/// Alias: ``swe_azalt`` (geometry core)
#[pyfunction]
#[pyo3(text_signature = "(dir, armc, eps_true, geopos, atpress, attemp, lapse_rate, xin)")]
#[allow(clippy::too_many_arguments)]
fn azalt(
    dir: &AzAltDir,
    armc: f64,
    eps_true: f64,
    geopos: [f64; 3],
    atpress: f64,
    attemp: f64,
    lapse_rate: f64,
    xin: [f64; 2],
) -> (f64, f64, f64) {
    let r = swisseph::azalt::azalt(
        dir.0, armc, eps_true, geopos, atpress, attemp, lapse_rate, xin,
    );
    (r[0], r[1], r[2])
}

/// Horizontal → ecliptic/equatorial (pure geometry, no de-refraction).
///
/// Returns ``(lon_or_ra, lat_or_dec)`` in degrees.
///
/// Alias: ``swe_azalt_rev`` (geometry core)
#[pyfunction]
#[pyo3(text_signature = "(dir, armc, eps_true, geolat, xin)")]
fn azalt_rev(dir: &HorDir, armc: f64, eps_true: f64, geolat: f64, xin: [f64; 2]) -> (f64, f64) {
    let r = swisseph::azalt::azalt_rev(dir.0, armc, eps_true, geolat, xin);
    (r[0], r[1])
}

// ---------------------------------------------------------------------------
// Module registration
// ---------------------------------------------------------------------------

pub fn register(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_class::<RefracDir>()?;
    m.add_class::<AzAltDir>()?;
    m.add_class::<HorDir>()?;
    m.add_function(wrap_pyfunction!(refrac, m)?)?;
    m.add_function(wrap_pyfunction!(refrac_extended, m)?)?;
    m.add_function(wrap_pyfunction!(azalt, m)?)?;
    m.add_function(wrap_pyfunction!(azalt_rev, m)?)?;
    Ok(())
}
