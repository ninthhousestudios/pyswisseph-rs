// SPDX-License-Identifier: AGPL-3.0-or-later
// Copyright (C) 2026 Ninth House Studios

use pyo3::create_exception;
use pyo3::prelude::*;

create_exception!(swisseph_rs, SwissephError, pyo3::exceptions::PyException);

create_exception!(swisseph_rs.errors, InvalidBody, SwissephError);
create_exception!(swisseph_rs.errors, UnsupportedFlags, SwissephError);
create_exception!(swisseph_rs.errors, InvalidHouseSystem, SwissephError);
create_exception!(swisseph_rs.errors, InvalidSiderealMode, SwissephError);
create_exception!(swisseph_rs.errors, InvalidCalendarType, SwissephError);
create_exception!(swisseph_rs.errors, InvalidDeltaTModel, SwissephError);
create_exception!(swisseph_rs.errors, InvalidPrecessionModel, SwissephError);
create_exception!(swisseph_rs.errors, InvalidDate, SwissephError);
create_exception!(swisseph_rs.errors, EphemerisNotAvailable, SwissephError);
create_exception!(swisseph_rs.errors, BeyondEphemerisLimits, SwissephError);
create_exception!(swisseph_rs.errors, FileNotFound, SwissephError);
create_exception!(swisseph_rs.errors, FileFormat, SwissephError);
create_exception!(swisseph_rs.errors, CircumpolarBody, SwissephError);
create_exception!(swisseph_rs.errors, InvalidTime, SwissephError);
create_exception!(swisseph_rs.errors, InvalidLeapSecond, SwissephError);
create_exception!(swisseph_rs.errors, UnsupportedEphemeris, SwissephError);
create_exception!(
    swisseph_rs.errors,
    SiderealModeRequiresFixedStars,
    SwissephError
);
create_exception!(swisseph_rs.errors, NoConvergence, SwissephError);
create_exception!(swisseph_rs.errors, CError, SwissephError);

pub fn to_pyerr(py: Python<'_>, e: swisseph::Error) -> PyErr {
    let msg = e.to_string();

    macro_rules! raise {
        ($exc:ident) => {{
            $exc::new_err(msg)
        }};
        ($exc:ident, $($attr:expr => $val:expr),+) => {{
            let pyerr = $exc::new_err(msg);
            let val = pyerr.value(py);
            $(let _ = val.setattr($attr, $val);)+
            pyerr
        }};
    }

    match &e {
        swisseph::Error::InvalidBody(id) => raise!(InvalidBody, "id" => *id),
        swisseph::Error::UnsupportedFlags(flags) => {
            raise!(UnsupportedFlags, "flags" => flags.bits())
        }
        swisseph::Error::InvalidHouseSystem(c) => {
            raise!(InvalidHouseSystem, "code" => *c as u32)
        }
        swisseph::Error::InvalidSiderealMode(id) => raise!(InvalidSiderealMode, "id" => *id),
        swisseph::Error::InvalidCalendarType(id) => raise!(InvalidCalendarType, "id" => *id),
        swisseph::Error::InvalidDeltaTModel(id) => raise!(InvalidDeltaTModel, "id" => *id),
        swisseph::Error::InvalidPrecessionModel(id) => {
            raise!(InvalidPrecessionModel, "id" => *id)
        }
        swisseph::Error::InvalidDate { year, month, day } => {
            raise!(InvalidDate, "year" => *year, "month" => *month, "day" => *day)
        }
        swisseph::Error::EphemerisNotAvailable { body, source } => {
            raise!(
                EphemerisNotAvailable,
                "body" => body.to_raw_id(),
                "source" => format!("{source:?}")
            )
        }
        swisseph::Error::BeyondEphemerisLimits { jd_tt, start, end } => {
            raise!(BeyondEphemerisLimits, "jd_tt" => *jd_tt, "start" => *start, "end" => *end)
        }
        swisseph::Error::FileNotFound(path) => {
            raise!(FileNotFound, "path" => path.to_string_lossy().as_ref())
        }
        swisseph::Error::FileFormat(detail) => raise!(FileFormat, "detail" => detail.as_str()),
        swisseph::Error::CircumpolarBody => raise!(CircumpolarBody),
        swisseph::Error::InvalidTime {
            hour,
            minute,
            second,
        } => {
            raise!(InvalidTime, "hour" => *hour, "minute" => *minute, "second" => *second)
        }
        swisseph::Error::InvalidLeapSecond { year, month, day } => {
            raise!(InvalidLeapSecond, "year" => *year, "month" => *month, "day" => *day)
        }
        swisseph::Error::UnsupportedEphemeris(source) => {
            raise!(UnsupportedEphemeris, "source" => format!("{source:?}"))
        }
        swisseph::Error::SiderealModeRequiresFixedStars(mode) => {
            raise!(SiderealModeRequiresFixedStars, "mode" => *mode as i32)
        }
        swisseph::Error::NoConvergence => raise!(NoConvergence),
        swisseph::Error::CError(detail) => raise!(CError, "detail" => detail.as_str()),
        // `swisseph::Error` is #[non_exhaustive]: a variant added upstream before
        // it gets its own exception class surfaces as the base class.
        _ => raise!(SwissephError),
    }
}

#[pyfunction]
fn _raise_variant(py: Python<'_>, name: &str) -> PyResult<()> {
    use swisseph::types::{Body, EphemerisSource, SiderealMode};
    use swisseph::CalcFlags;

    let e = match name {
        "InvalidBody" => swisseph::Error::InvalidBody(999),
        "UnsupportedFlags" => swisseph::Error::UnsupportedFlags(CalcFlags::empty()),
        "InvalidHouseSystem" => swisseph::Error::InvalidHouseSystem(b'Z'),
        "InvalidSiderealMode" => swisseph::Error::InvalidSiderealMode(999),
        "InvalidCalendarType" => swisseph::Error::InvalidCalendarType(99),
        "InvalidDeltaTModel" => swisseph::Error::InvalidDeltaTModel(99),
        "InvalidPrecessionModel" => swisseph::Error::InvalidPrecessionModel(99),
        "InvalidDate" => swisseph::Error::InvalidDate {
            year: 2000,
            month: 13,
            day: 1.0,
        },
        "EphemerisNotAvailable" => swisseph::Error::EphemerisNotAvailable {
            body: Body::Sun,
            source: EphemerisSource::Jpl,
        },
        "BeyondEphemerisLimits" => swisseph::Error::BeyondEphemerisLimits {
            jd_tt: 0.0,
            start: 100.0,
            end: 200.0,
        },
        "FileNotFound" => {
            swisseph::Error::FileNotFound(std::path::PathBuf::from("/missing/ephe.se1"))
        }
        "FileFormat" => swisseph::Error::FileFormat("corrupt header".into()),
        "CircumpolarBody" => swisseph::Error::CircumpolarBody,
        "InvalidTime" => swisseph::Error::InvalidTime {
            hour: 25,
            minute: 0,
            second: 0.0,
        },
        "InvalidLeapSecond" => swisseph::Error::InvalidLeapSecond {
            year: 2000,
            month: 6,
            day: 15,
        },
        "UnsupportedEphemeris" => swisseph::Error::UnsupportedEphemeris(EphemerisSource::Jpl),
        "SiderealModeRequiresFixedStars" => {
            swisseph::Error::SiderealModeRequiresFixedStars(SiderealMode::FaganBradley)
        }
        "NoConvergence" => swisseph::Error::NoConvergence,
        "CError" => swisseph::Error::CError("something went wrong".into()),
        _ => {
            return Err(pyo3::exceptions::PyValueError::new_err(format!(
                "unknown variant: {name}"
            )))
        }
    };
    Err(to_pyerr(py, e))
}

pub fn register(m: &Bound<'_, PyModule>) -> PyResult<()> {
    let py = m.py();
    m.add("SwissephError", py.get_type::<SwissephError>())?;
    m.add("InvalidBody", py.get_type::<InvalidBody>())?;
    m.add("UnsupportedFlags", py.get_type::<UnsupportedFlags>())?;
    m.add("InvalidHouseSystem", py.get_type::<InvalidHouseSystem>())?;
    m.add("InvalidSiderealMode", py.get_type::<InvalidSiderealMode>())?;
    m.add("InvalidCalendarType", py.get_type::<InvalidCalendarType>())?;
    m.add("InvalidDeltaTModel", py.get_type::<InvalidDeltaTModel>())?;
    m.add(
        "InvalidPrecessionModel",
        py.get_type::<InvalidPrecessionModel>(),
    )?;
    m.add("InvalidDate", py.get_type::<InvalidDate>())?;
    m.add(
        "EphemerisNotAvailable",
        py.get_type::<EphemerisNotAvailable>(),
    )?;
    m.add(
        "BeyondEphemerisLimits",
        py.get_type::<BeyondEphemerisLimits>(),
    )?;
    m.add("FileNotFound", py.get_type::<FileNotFound>())?;
    m.add("FileFormat", py.get_type::<FileFormat>())?;
    m.add("CircumpolarBody", py.get_type::<CircumpolarBody>())?;
    m.add("InvalidTime", py.get_type::<InvalidTime>())?;
    m.add("InvalidLeapSecond", py.get_type::<InvalidLeapSecond>())?;
    m.add(
        "UnsupportedEphemeris",
        py.get_type::<UnsupportedEphemeris>(),
    )?;
    m.add(
        "SiderealModeRequiresFixedStars",
        py.get_type::<SiderealModeRequiresFixedStars>(),
    )?;
    m.add("NoConvergence", py.get_type::<NoConvergence>())?;
    m.add("CError", py.get_type::<CError>())?;
    m.add_function(wrap_pyfunction!(_raise_variant, m)?)?;
    Ok(())
}
