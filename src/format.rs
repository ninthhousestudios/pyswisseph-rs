// SPDX-License-Identifier: AGPL-3.0-or-later
// Copyright (C) 2026 Ninth House Studios

use pyo3::prelude::*;

/// Round centisecond angle to nearest arcsecond with zodiac-boundary guard.
///
/// Alias: ``swe_csroundsec``
#[pyfunction]
fn csroundsec(x: i32) -> i32 {
    swisseph::format::csroundsec(x)
}

/// Format centisecond angle as ``"HH:MM:SS"`` (or ``"HH:MM"`` if suppress_zero and seconds==0).
///
/// Alias: ``swe_cs2timestr``
#[pyfunction]
#[pyo3(text_signature = "(t, sep, suppress_zero)")]
fn cs2timestr(t: i32, sep: char, suppress_zero: bool) -> String {
    swisseph::format::cs2timestr(t, sep, suppress_zero)
}

/// Format centisecond angle as longitude/latitude string with direction letter.
///
/// Alias: ``swe_cs2lonlatstr``
#[pyfunction]
#[pyo3(text_signature = "(t, pchar, mchar)")]
fn cs2lonlatstr(t: i32, pchar: char, mchar: char) -> String {
    swisseph::format::cs2lonlatstr(t, pchar, mchar)
}

/// Format centisecond angle as degrees-within-sign (truncated, wraps into [0, 30°)).
///
/// Alias: ``swe_cs2degstr``
#[pyfunction]
fn cs2degstr(t: i32) -> String {
    swisseph::format::cs2degstr(t)
}

// ---------------------------------------------------------------------------
// Module registration
// ---------------------------------------------------------------------------

pub fn register(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(csroundsec, m)?)?;
    m.add_function(wrap_pyfunction!(cs2timestr, m)?)?;
    m.add_function(wrap_pyfunction!(cs2lonlatstr, m)?)?;
    m.add_function(wrap_pyfunction!(cs2degstr, m)?)?;
    Ok(())
}
