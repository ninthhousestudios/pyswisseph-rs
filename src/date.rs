// SPDX-License-Identifier: AGPL-3.0-or-later
// Copyright (C) 2026 Ninth House Studios

use pyo3::prelude::*;
use pyo3::types::PyTuple;
use swisseph::date;
use swisseph::types::CalendarType;

use crate::ephemeris::Ephemeris;
use crate::errors::to_pyerr;
use crate::types::UtcComponents;

// ---------------------------------------------------------------------------
// julday / revjul
// ---------------------------------------------------------------------------

/// Convert a calendar date to Julian Day number.
///
/// Alias: ``swe_julday``
#[pyfunction]
#[pyo3(signature = (year, month, day, hour, cal))]
fn julday(py: Python<'_>, year: i32, month: i32, day: i32, hour: f64, cal: i32) -> PyResult<f64> {
    let cal = CalendarType::try_from(cal).map_err(|e| to_pyerr(py, e))?;
    Ok(date::julday(year, month, day, hour, cal))
}

/// Convert a Julian Day to calendar date components.
///
/// Alias: ``swe_revjul``
#[pyfunction]
#[pyo3(text_signature = "(jd, cal)")]
fn revjul(py: Python<'_>, jd: f64, cal: i32) -> PyResult<(i32, i32, i32, f64)> {
    let cal = CalendarType::try_from(cal).map_err(|e| to_pyerr(py, e))?;
    Ok(date::revjul(jd, cal))
}

// ---------------------------------------------------------------------------
// date_conversion / day_of_week
// ---------------------------------------------------------------------------

/// Validate and convert a calendar date to Julian Day (rejects e.g. Feb 30).
///
/// Alias: ``swe_date_conversion``
#[pyfunction]
#[pyo3(text_signature = "(year, month, day, hour, cal)")]
fn date_conversion(
    py: Python<'_>,
    year: i32,
    month: i32,
    day: i32,
    hour: f64,
    cal: i32,
) -> PyResult<f64> {
    let cal = CalendarType::try_from(cal).map_err(|e| to_pyerr(py, e))?;
    date::date_conversion(year, month, day, hour, cal).map_err(|e| to_pyerr(py, e))
}

/// Day of the week for a Julian Day: 0=Monday .. 6=Sunday.
///
/// Alias: ``swe_day_of_week``
#[pyfunction]
#[pyo3(text_signature = "(jd)")]
fn day_of_week(jd: f64) -> u8 {
    date::day_of_week(jd)
}

// ---------------------------------------------------------------------------
// utc_time_zone
// ---------------------------------------------------------------------------

/// Shift a UTC date/time by a time-zone offset (hours, east positive).
///
/// Alias: ``swe_utc_time_zone``
#[pyfunction]
#[pyo3(text_signature = "(utc, tz_offset)")]
fn utc_time_zone(utc: &UtcComponents, tz_offset: f64) -> UtcComponents {
    let rust_utc: swisseph::types::UtcComponents = utc.into();
    date::utc_time_zone(&rust_utc, tz_offset).into()
}

// ---------------------------------------------------------------------------
// utc_to_jd / jdet_to_utc / jdut1_to_utc
// ---------------------------------------------------------------------------

/// Convert UTC date/time to Julian Day (TT and UT1), using the Ephemeris for
/// leap seconds and delta-T.
///
/// Alias: ``swe_utc_to_jd``
#[pyfunction]
#[pyo3(text_signature = "(utc, cal, eph)")]
fn utc_to_jd(
    py: Python<'_>,
    utc: &UtcComponents,
    cal: i32,
    eph: &Ephemeris,
) -> PyResult<crate::types::UtcToJd> {
    let cal = CalendarType::try_from(cal).map_err(|e| to_pyerr(py, e))?;
    let rust_utc: swisseph::types::UtcComponents = utc.into();
    date::utc_to_jd(&rust_utc, cal, eph.inner.leap_seconds(), &eph.inner)
        .map(crate::types::UtcToJd::from)
        .map_err(|e| to_pyerr(py, e))
}

/// Convert Julian Day (TT) to UTC date/time.
///
/// Alias: ``swe_jdet_to_utc``
#[pyfunction]
#[pyo3(text_signature = "(jd_tt, cal, eph)")]
fn jdet_to_utc(py: Python<'_>, jd_tt: f64, cal: i32, eph: &Ephemeris) -> PyResult<UtcComponents> {
    let cal = CalendarType::try_from(cal).map_err(|e| to_pyerr(py, e))?;
    let result = date::jdet_to_utc(
        swisseph::types::JdTt(jd_tt),
        cal,
        eph.inner.leap_seconds(),
        &eph.inner,
    );
    Ok(result.into())
}

/// Convert Julian Day (UT1) to UTC date/time.
///
/// Alias: ``swe_jdut1_to_utc``
#[pyfunction]
#[pyo3(text_signature = "(jd_ut, cal, eph)")]
fn jdut1_to_utc(py: Python<'_>, jd_ut: f64, cal: i32, eph: &Ephemeris) -> PyResult<UtcComponents> {
    let cal = CalendarType::try_from(cal).map_err(|e| to_pyerr(py, e))?;
    let result = date::jdut1_to_utc(
        swisseph::types::JdUt1(jd_ut),
        cal,
        eph.inner.leap_seconds(),
        &eph.inner,
    );
    Ok(result.into())
}

// ---------------------------------------------------------------------------
// LEAP_SECONDS constant
// ---------------------------------------------------------------------------

// Registered in register() below as a module-level tuple.

// ---------------------------------------------------------------------------
// Module registration
// ---------------------------------------------------------------------------

pub fn register(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(julday, m)?)?;
    m.add_function(wrap_pyfunction!(revjul, m)?)?;
    m.add_function(wrap_pyfunction!(date_conversion, m)?)?;
    m.add_function(wrap_pyfunction!(day_of_week, m)?)?;
    m.add_function(wrap_pyfunction!(utc_time_zone, m)?)?;
    m.add_function(wrap_pyfunction!(utc_to_jd, m)?)?;
    m.add_function(wrap_pyfunction!(jdet_to_utc, m)?)?;
    m.add_function(wrap_pyfunction!(jdut1_to_utc, m)?)?;
    let leap_secs = PyTuple::new(m.py(), date::LEAP_SECONDS)?;
    m.add("LEAP_SECONDS", leap_secs)?;
    Ok(())
}
