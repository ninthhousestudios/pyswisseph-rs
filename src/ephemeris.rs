// SPDX-License-Identifier: AGPL-3.0-or-later
// Copyright (C) 2026 Ninth House Studios

use pyo3::prelude::*;

use crate::config::EphemerisConfig;
use crate::eclipse::{
    EclipseHow, EclipseWhere, LunarEclipseGlobal, LunarEclipseLocal, OccultGlobal, OccultLocal,
    SolarEclipseGlobal, SolarEclipseLocal,
};
use crate::errors::to_pyerr;
use crate::flags::{CalcFlags, EclipseFlags, HeliacalFlags, NodApsMethod, RiseSetFlags};
use crate::heliacal::{
    HeliacalAngleResult, HeliacalEvent, HeliacalEventType, HeliacalPheno, VisLimitResult,
};
use crate::houses::HouseResult;
use crate::phenomena::{NodesApsides, OrbitalElements, Phenomena};
use crate::types::{Body, FileData, FileDataKind, HouseSystem};

// ---------------------------------------------------------------------------
// RiseSetResult
// ---------------------------------------------------------------------------

#[pyclass(frozen, get_all, module = "swisseph_rs.ephemeris")]
#[derive(Clone)]
pub struct RiseSetResult {
    pub time: f64,
}

#[pymethods]
impl RiseSetResult {
    fn __repr__(&self) -> String {
        format!("RiseSetResult(time={:.6})", self.time)
    }
}

impl From<swisseph::riseset::RiseSetResult> for RiseSetResult {
    fn from(r: swisseph::riseset::RiseSetResult) -> Self {
        Self { time: r.time }
    }
}

// ---------------------------------------------------------------------------
// CalcResult
// ---------------------------------------------------------------------------

#[pyclass(frozen, module = "swisseph_rs.ephemeris")]
pub struct CalcResult {
    #[pyo3(get)]
    data: (f64, f64, f64, f64, f64, f64),
    #[pyo3(get)]
    flags_used: CalcFlags,
}

impl From<swisseph::CalcResult> for CalcResult {
    fn from(r: swisseph::CalcResult) -> Self {
        let d = r.data;
        Self {
            data: (d[0], d[1], d[2], d[3], d[4], d[5]),
            flags_used: CalcFlags(r.flags_used.bits()),
        }
    }
}

#[pymethods]
impl CalcResult {
    fn __repr__(&self) -> String {
        format!(
            "CalcResult(data=({:.6}, {:.6}, {:.6}, {:.6}, {:.6}, {:.6}), flags_used=CalcFlags({}))",
            self.data.0,
            self.data.1,
            self.data.2,
            self.data.3,
            self.data.4,
            self.data.5,
            self.flags_used.0,
        )
    }
}

// ---------------------------------------------------------------------------
// Ephemeris
// ---------------------------------------------------------------------------

#[pyclass(frozen, module = "swisseph_rs.ephemeris")]
pub struct Ephemeris {
    pub(crate) inner: swisseph::Ephemeris,
}

#[pymethods]
impl Ephemeris {
    #[new]
    fn py_new(py: Python<'_>, config: &EphemerisConfig) -> PyResult<Self> {
        let rust_config: swisseph::config::EphemerisConfig = config.into();
        let inner = py
            .allow_threads(|| swisseph::Ephemeris::new(rust_config))
            .map_err(|e| to_pyerr(py, e))?;
        Ok(Self { inner })
    }

    fn config(&self, py: Python<'_>) -> EphemerisConfig {
        py.allow_threads(|| self.inner.config().clone()).into()
    }

    fn effective_config(
        &self,
        py: Python<'_>,
        flags: &CalcFlags,
        config: &EphemerisConfig,
    ) -> EphemerisConfig {
        let rust_config: swisseph::config::EphemerisConfig = config.into();
        let flags = swisseph::CalcFlags::from_bits_retain(flags.0);
        py.allow_threads(|| {
            self.inner
                .effective_config(flags, &rust_config)
                .into_owned()
        })
        .into()
    }

    fn leap_seconds(&self, py: Python<'_>) -> Vec<i32> {
        py.allow_threads(|| self.inner.leap_seconds().to_vec())
    }

    fn delta_t(&self, py: Python<'_>, jd_ut: f64) -> f64 {
        use swisseph::types::DeltaT;
        py.allow_threads(|| self.inner.delta_t(swisseph::types::JdUt1(jd_ut)))
    }

    /// Display name for a body (built-in table, file header, or fictitious catalog).
    ///
    /// Alias: ``swe_get_planet_name``
    fn get_planet_name(&self, py: Python<'_>, body: &Body) -> String {
        let rust_body = body.0;
        py.allow_threads(|| self.inner.get_planet_name(rust_body))
    }

    /// Ephemeris file covering the given epoch, or ``None`` for Moshier source.
    ///
    /// Alias: ``swe_get_current_file_data``
    fn file_data(&self, py: Python<'_>, kind: &FileDataKind, jd: f64) -> Option<FileData> {
        let rust_kind = kind.0;
        py.allow_threads(|| self.inner.file_data(rust_kind, jd))
            .map(FileData::from)
    }

    fn file_data_for_body(&self, py: Python<'_>, body: &Body, jd: f64) -> Option<FileData> {
        let rust_body = body.0;
        py.allow_threads(|| self.inner.file_data_for_body(rust_body, jd))
            .map(FileData::from)
    }

    /// Calculate positions of a body at a given Julian Day (TT).
    ///
    /// Alias: ``swe_calc``
    #[pyo3(text_signature = "(self, jd_tt, body, flags)")]
    fn calc(
        &self,
        py: Python<'_>,
        jd_tt: f64,
        body: &Body,
        flags: &CalcFlags,
    ) -> PyResult<CalcResult> {
        let rust_body = body.0;
        let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
        py.allow_threads(|| self.inner.calc(jd_tt, rust_body, rust_flags))
            .map(CalcResult::from)
            .map_err(|e| to_pyerr(py, e))
    }

    /// Same as :meth:`calc` but with an explicit config override.
    #[pyo3(text_signature = "(self, jd_tt, body, flags, config)")]
    fn calc_with_config(
        &self,
        py: Python<'_>,
        jd_tt: f64,
        body: &Body,
        flags: &CalcFlags,
        config: &EphemerisConfig,
    ) -> PyResult<CalcResult> {
        let rust_body = body.0;
        let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
        let rust_config: swisseph::config::EphemerisConfig = config.into();
        py.allow_threads(|| {
            self.inner
                .calc_with_config(jd_tt, rust_body, rust_flags, &rust_config)
        })
        .map(CalcResult::from)
        .map_err(|e| to_pyerr(py, e))
    }

    /// Calculate positions of a body at a given Julian Day (UT).
    ///
    /// Alias: ``swe_calc_ut``
    #[pyo3(text_signature = "(self, jd_ut, body, flags)")]
    fn calc_ut(
        &self,
        py: Python<'_>,
        jd_ut: f64,
        body: &Body,
        flags: &CalcFlags,
    ) -> PyResult<CalcResult> {
        let rust_body = body.0;
        let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
        py.allow_threads(|| self.inner.calc_ut(jd_ut, rust_body, rust_flags))
            .map(CalcResult::from)
            .map_err(|e| to_pyerr(py, e))
    }

    /// Same as :meth:`calc_ut` but with an explicit config override.
    #[pyo3(text_signature = "(self, jd_ut, body, flags, config)")]
    fn calc_ut_with_config(
        &self,
        py: Python<'_>,
        jd_ut: f64,
        body: &Body,
        flags: &CalcFlags,
        config: &EphemerisConfig,
    ) -> PyResult<CalcResult> {
        let rust_body = body.0;
        let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
        let rust_config: swisseph::config::EphemerisConfig = config.into();
        py.allow_threads(|| {
            self.inner
                .calc_ut_with_config(jd_ut, rust_body, rust_flags, &rust_config)
        })
        .map(CalcResult::from)
        .map_err(|e| to_pyerr(py, e))
    }

    /// Compute house cusps and angular points at a Julian Day (UT).
    ///
    /// Alias: ``swe_houses``
    #[pyo3(text_signature = "(self, tjd_ut, geolat, geolon, hsys)")]
    fn houses(
        &self,
        py: Python<'_>,
        tjd_ut: f64,
        geolat: f64,
        geolon: f64,
        hsys: &HouseSystem,
    ) -> PyResult<HouseResult> {
        let rust_hsys = hsys.0;
        py.allow_threads(|| self.inner.houses(tjd_ut, geolat, geolon, rust_hsys))
            .map(HouseResult::from)
            .map_err(|e| to_pyerr(py, e))
    }

    /// Compute house cusps with flags at a Julian Day (UT).
    ///
    /// Alias: ``swe_houses_ex``
    #[pyo3(text_signature = "(self, tjd_ut, flags, geolat, geolon, hsys)")]
    fn houses_ex(
        &self,
        py: Python<'_>,
        tjd_ut: f64,
        flags: &CalcFlags,
        geolat: f64,
        geolon: f64,
        hsys: &HouseSystem,
    ) -> PyResult<HouseResult> {
        let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
        let rust_hsys = hsys.0;
        py.allow_threads(|| {
            self.inner
                .houses_ex(tjd_ut, rust_flags, geolat, geolon, rust_hsys)
        })
        .map(HouseResult::from)
        .map_err(|e| to_pyerr(py, e))
    }

    /// Compute house cusps with flags and speeds at a Julian Day (UT).
    ///
    /// Alias: ``swe_houses_ex2``
    #[pyo3(text_signature = "(self, tjd_ut, flags, geolat, geolon, hsys)")]
    fn houses_ex2(
        &self,
        py: Python<'_>,
        tjd_ut: f64,
        flags: &CalcFlags,
        geolat: f64,
        geolon: f64,
        hsys: &HouseSystem,
    ) -> PyResult<HouseResult> {
        let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
        let rust_hsys = hsys.0;
        py.allow_threads(|| {
            self.inner
                .houses_ex2(tjd_ut, rust_flags, geolat, geolon, rust_hsys)
        })
        .map(HouseResult::from)
        .map_err(|e| to_pyerr(py, e))
    }

    /// Gauquelin sector position at a Julian Day (UT).
    ///
    /// Alias: ``swe_gauquelin_sector``
    #[pyo3(text_signature = "(self, t_ut, body, starname, flags, imeth, geopos, atpress, attemp)")]
    #[allow(clippy::too_many_arguments)]
    fn gauquelin_sector(
        &self,
        py: Python<'_>,
        t_ut: f64,
        body: &Body,
        starname: Option<&str>,
        flags: &CalcFlags,
        imeth: i32,
        geopos: [f64; 3],
        atpress: f64,
        attemp: f64,
    ) -> PyResult<f64> {
        let rust_body = body.0;
        let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
        let owned_star: Option<String> = starname.map(|s| s.to_owned());
        py.allow_threads(|| {
            self.inner.gauquelin_sector(
                t_ut,
                rust_body,
                owned_star.as_deref(),
                rust_flags,
                imeth,
                geopos,
                atpress,
                attemp,
            )
        })
        .map_err(|e| to_pyerr(py, e))
    }

    /// Geometric Gauquelin sector (imeth 0 or 1) at a Julian Day (UT).
    ///
    /// Alias: ``swe_gauquelin_sector``
    #[pyo3(text_signature = "(self, t_ut, body, starname, imeth, flags, geolon, geolat)")]
    #[allow(clippy::too_many_arguments)]
    fn gauquelin_sector_geometric(
        &self,
        py: Python<'_>,
        t_ut: f64,
        body: &Body,
        starname: Option<&str>,
        imeth: i32,
        flags: &CalcFlags,
        geolon: f64,
        geolat: f64,
    ) -> PyResult<f64> {
        let rust_body = body.0;
        let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
        let owned_star: Option<String> = starname.map(|s| s.to_owned());
        py.allow_threads(|| {
            self.inner.gauquelin_sector_geometric(
                t_ut,
                rust_body,
                owned_star.as_deref(),
                imeth,
                rust_flags,
                geolon,
                geolat,
            )
        })
        .map_err(|e| to_pyerr(py, e))
    }

    // -------------------------------------------------------------------
    // Eclipses & occultations
    // -------------------------------------------------------------------

    /// Geographic position of central line of a solar eclipse at ``tjd_ut`` (UT1).
    ///
    /// Alias: ``swe_sol_eclipse_where``
    #[pyo3(text_signature = "(self, tjd_ut, ifl)")]
    fn sol_eclipse_where(
        &self,
        py: Python<'_>,
        tjd_ut: f64,
        ifl: &CalcFlags,
    ) -> PyResult<EclipseWhere> {
        let rust_flags = swisseph::CalcFlags::from_bits_retain(ifl.0);
        py.allow_threads(|| self.inner.sol_eclipse_where(tjd_ut, rust_flags))
            .map(EclipseWhere::from)
            .map_err(|e| to_pyerr(py, e))
    }

    /// Raw local eclipse/occultation circumstances (bare internal eclipse_how).
    #[pyo3(text_signature = "(self, tjd_ut, ipl, starname, ifl, geopos)")]
    fn eclipse_how_at(
        &self,
        py: Python<'_>,
        tjd_ut: f64,
        ipl: &Body,
        starname: Option<&str>,
        ifl: &CalcFlags,
        geopos: [f64; 3],
    ) -> PyResult<EclipseHow> {
        let rust_body = ipl.0;
        let rust_flags = swisseph::CalcFlags::from_bits_retain(ifl.0);
        let owned_star: Option<String> = starname.map(|s| s.to_owned());
        py.allow_threads(|| {
            self.inner
                .eclipse_how_at(tjd_ut, rust_body, owned_star.as_deref(), rust_flags, geopos)
        })
        .map(EclipseHow::from)
        .map_err(|e| to_pyerr(py, e))
    }

    /// Local circumstances of a solar eclipse at a specific observer.
    ///
    /// Alias: ``swe_sol_eclipse_how``
    #[pyo3(text_signature = "(self, tjd_ut, ifl, geopos)")]
    fn sol_eclipse_how(
        &self,
        py: Python<'_>,
        tjd_ut: f64,
        ifl: &CalcFlags,
        geopos: [f64; 3],
    ) -> PyResult<EclipseHow> {
        let rust_flags = swisseph::CalcFlags::from_bits_retain(ifl.0);
        py.allow_threads(|| self.inner.sol_eclipse_how(tjd_ut, rust_flags, geopos))
            .map(EclipseHow::from)
            .map_err(|e| to_pyerr(py, e))
    }

    /// Global solar eclipse search from ``tjd_start`` (UT1).
    ///
    /// Alias: ``swe_sol_eclipse_when_glob``
    #[pyo3(text_signature = "(self, tjd_start, ifl, ifltype, backward)")]
    fn sol_eclipse_when_glob(
        &self,
        py: Python<'_>,
        tjd_start: f64,
        ifl: &CalcFlags,
        ifltype: &EclipseFlags,
        backward: bool,
    ) -> PyResult<SolarEclipseGlobal> {
        let rust_flags = swisseph::CalcFlags::from_bits_retain(ifl.0);
        let rust_ecl = swisseph::EclipseFlags::from_bits_retain(ifltype.0);
        py.allow_threads(|| {
            self.inner
                .sol_eclipse_when_glob(tjd_start, rust_flags, rust_ecl, backward)
        })
        .map(SolarEclipseGlobal::from)
        .map_err(|e| to_pyerr(py, e))
    }

    /// Local solar eclipse search from ``tjd_start`` (UT1).
    ///
    /// Alias: ``swe_sol_eclipse_when_loc``
    #[pyo3(text_signature = "(self, tjd_start, ifl, geopos, backward)")]
    fn sol_eclipse_when_loc(
        &self,
        py: Python<'_>,
        tjd_start: f64,
        ifl: &CalcFlags,
        geopos: [f64; 3],
        backward: bool,
    ) -> PyResult<SolarEclipseLocal> {
        let rust_flags = swisseph::CalcFlags::from_bits_retain(ifl.0);
        py.allow_threads(|| {
            self.inner
                .sol_eclipse_when_loc(tjd_start, rust_flags, geopos, backward)
        })
        .map(SolarEclipseLocal::from)
        .map_err(|e| to_pyerr(py, e))
    }

    /// Local circumstances of a lunar eclipse at ``tjd_ut`` (UT1).
    ///
    /// Alias: ``swe_lun_eclipse_how``
    #[pyo3(text_signature = "(self, tjd_ut, ifl, geopos)")]
    fn lun_eclipse_how(
        &self,
        py: Python<'_>,
        tjd_ut: f64,
        ifl: &CalcFlags,
        geopos: [f64; 3],
    ) -> PyResult<crate::eclipse::LunarEclipseHow> {
        let rust_flags = swisseph::CalcFlags::from_bits_retain(ifl.0);
        py.allow_threads(|| self.inner.lun_eclipse_how(tjd_ut, rust_flags, geopos))
            .map(crate::eclipse::LunarEclipseHow::from)
            .map_err(|e| to_pyerr(py, e))
    }

    /// Global lunar eclipse search from ``tjd_start`` (UT1).
    ///
    /// Alias: ``swe_lun_eclipse_when``
    #[pyo3(text_signature = "(self, tjd_start, ifl, ifltype, backward)")]
    fn lun_eclipse_when(
        &self,
        py: Python<'_>,
        tjd_start: f64,
        ifl: &CalcFlags,
        ifltype: &EclipseFlags,
        backward: bool,
    ) -> PyResult<LunarEclipseGlobal> {
        let rust_flags = swisseph::CalcFlags::from_bits_retain(ifl.0);
        let rust_ecl = swisseph::EclipseFlags::from_bits_retain(ifltype.0);
        py.allow_threads(|| {
            self.inner
                .lun_eclipse_when(tjd_start, rust_flags, rust_ecl, backward)
        })
        .map(LunarEclipseGlobal::from)
        .map_err(|e| to_pyerr(py, e))
    }

    /// Local lunar eclipse search from ``tjd_start`` (UT1).
    ///
    /// Alias: ``swe_lun_eclipse_when_loc``
    #[pyo3(text_signature = "(self, tjd_start, ifl, geopos, backward)")]
    fn lun_eclipse_when_loc(
        &self,
        py: Python<'_>,
        tjd_start: f64,
        ifl: &CalcFlags,
        geopos: [f64; 3],
        backward: bool,
    ) -> PyResult<LunarEclipseLocal> {
        let rust_flags = swisseph::CalcFlags::from_bits_retain(ifl.0);
        py.allow_threads(|| {
            self.inner
                .lun_eclipse_when_loc(tjd_start, rust_flags, geopos, backward)
        })
        .map(LunarEclipseLocal::from)
        .map_err(|e| to_pyerr(py, e))
    }

    /// Geographic position of maximal lunar occultation at ``tjd_ut`` (UT1).
    ///
    /// Alias: ``swe_lun_occult_where``
    #[pyo3(text_signature = "(self, tjd_ut, body, starname, ifl)")]
    fn lun_occult_where(
        &self,
        py: Python<'_>,
        tjd_ut: f64,
        body: &Body,
        starname: Option<&str>,
        ifl: &CalcFlags,
    ) -> PyResult<EclipseWhere> {
        let rust_body = body.0;
        let rust_flags = swisseph::CalcFlags::from_bits_retain(ifl.0);
        let owned_star: Option<String> = starname.map(|s| s.to_owned());
        py.allow_threads(|| {
            self.inner
                .lun_occult_where(tjd_ut, rust_body, owned_star.as_deref(), rust_flags)
        })
        .map(EclipseWhere::from)
        .map_err(|e| to_pyerr(py, e))
    }

    /// Global occultation search from ``tjd_start`` (UT1).
    ///
    /// Alias: ``swe_lun_occult_when_glob``
    #[pyo3(text_signature = "(self, tjd_start, body, starname, ifl, ifltype, backward)")]
    #[allow(clippy::too_many_arguments)]
    fn lun_occult_when_glob(
        &self,
        py: Python<'_>,
        tjd_start: f64,
        body: &Body,
        starname: Option<&str>,
        ifl: &CalcFlags,
        ifltype: &EclipseFlags,
        backward: bool,
    ) -> PyResult<OccultGlobal> {
        let rust_body = body.0;
        let rust_flags = swisseph::CalcFlags::from_bits_retain(ifl.0);
        let rust_ecl = swisseph::EclipseFlags::from_bits_retain(ifltype.0);
        let owned_star: Option<String> = starname.map(|s| s.to_owned());
        py.allow_threads(|| {
            self.inner.lun_occult_when_glob(
                tjd_start,
                rust_body,
                owned_star.as_deref(),
                rust_flags,
                rust_ecl,
                backward,
            )
        })
        .map(OccultGlobal::from)
        .map_err(|e| to_pyerr(py, e))
    }

    /// Local occultation search from ``tjd_start`` (UT1).
    ///
    /// Alias: ``swe_lun_occult_when_loc``
    #[pyo3(text_signature = "(self, tjd_start, body, starname, ifl, geopos, backward)")]
    #[allow(clippy::too_many_arguments)]
    fn lun_occult_when_loc(
        &self,
        py: Python<'_>,
        tjd_start: f64,
        body: &Body,
        starname: Option<&str>,
        ifl: &CalcFlags,
        geopos: [f64; 3],
        backward: bool,
    ) -> PyResult<OccultLocal> {
        let rust_body = body.0;
        let rust_flags = swisseph::CalcFlags::from_bits_retain(ifl.0);
        let owned_star: Option<String> = starname.map(|s| s.to_owned());
        py.allow_threads(|| {
            self.inner.lun_occult_when_loc(
                tjd_start,
                rust_body,
                owned_star.as_deref(),
                rust_flags,
                geopos,
                backward,
            )
        })
        .map(OccultLocal::from)
        .map_err(|e| to_pyerr(py, e))
    }

    // -------------------------------------------------------------------
    // Rise / set / transit
    // -------------------------------------------------------------------

    /// Rise/set/meridian-transit search with true-horizon altitude.
    ///
    /// Alias: ``swe_rise_trans_true_hor``
    #[pyo3(
        text_signature = "(self, tjd_ut, body, starname, epheflag, rsmi, geopos, atpress, attemp, horhgt)"
    )]
    #[allow(clippy::too_many_arguments)]
    fn rise_trans_true_hor(
        &self,
        py: Python<'_>,
        tjd_ut: f64,
        body: &Body,
        starname: Option<&str>,
        epheflag: &CalcFlags,
        rsmi: &RiseSetFlags,
        geopos: [f64; 3],
        atpress: f64,
        attemp: f64,
        horhgt: f64,
    ) -> PyResult<RiseSetResult> {
        let rust_body = body.0;
        let rust_flags = swisseph::CalcFlags::from_bits_retain(epheflag.0);
        let rust_rsmi = swisseph::RiseSetFlags::from_bits_retain(rsmi.0);
        let owned_star: Option<String> = starname.map(|s| s.to_owned());
        py.allow_threads(|| {
            self.inner.rise_trans_true_hor(
                tjd_ut,
                rust_body,
                owned_star.as_deref(),
                rust_flags,
                rust_rsmi,
                geopos,
                atpress,
                attemp,
                horhgt,
            )
        })
        .map(RiseSetResult::from)
        .map_err(|e| to_pyerr(py, e))
    }

    /// Rise/set/meridian-transit search (fast algorithm when eligible).
    ///
    /// Alias: ``swe_rise_trans``
    #[pyo3(
        text_signature = "(self, tjd_ut, body, starname, epheflag, rsmi, geopos, atpress, attemp)"
    )]
    #[allow(clippy::too_many_arguments)]
    fn rise_trans(
        &self,
        py: Python<'_>,
        tjd_ut: f64,
        body: &Body,
        starname: Option<&str>,
        epheflag: &CalcFlags,
        rsmi: &RiseSetFlags,
        geopos: [f64; 3],
        atpress: f64,
        attemp: f64,
    ) -> PyResult<RiseSetResult> {
        let rust_body = body.0;
        let rust_flags = swisseph::CalcFlags::from_bits_retain(epheflag.0);
        let rust_rsmi = swisseph::RiseSetFlags::from_bits_retain(rsmi.0);
        let owned_star: Option<String> = starname.map(|s| s.to_owned());
        py.allow_threads(|| {
            self.inner.rise_trans(
                tjd_ut,
                rust_body,
                owned_star.as_deref(),
                rust_flags,
                rust_rsmi,
                geopos,
                atpress,
                attemp,
            )
        })
        .map(RiseSetResult::from)
        .map_err(|e| to_pyerr(py, e))
    }

    // -------------------------------------------------------------------
    // Crossings
    // -------------------------------------------------------------------

    /// Sun longitude crossing (TT).
    ///
    /// Alias: ``swe_solcross``
    #[pyo3(text_signature = "(self, x2cross, jd_et, flags)")]
    fn solcross(
        &self,
        py: Python<'_>,
        x2cross: f64,
        jd_et: f64,
        flags: &CalcFlags,
    ) -> PyResult<f64> {
        let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
        py.allow_threads(|| self.inner.solcross(x2cross, jd_et, rust_flags))
            .map_err(|e| to_pyerr(py, e))
    }

    /// Sun longitude crossing (UT).
    ///
    /// Alias: ``swe_solcross_ut``
    #[pyo3(text_signature = "(self, x2cross, jd_ut, flags)")]
    fn solcross_ut(
        &self,
        py: Python<'_>,
        x2cross: f64,
        jd_ut: f64,
        flags: &CalcFlags,
    ) -> PyResult<f64> {
        let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
        py.allow_threads(|| self.inner.solcross_ut(x2cross, jd_ut, rust_flags))
            .map_err(|e| to_pyerr(py, e))
    }

    /// Moon longitude crossing (TT).
    ///
    /// Alias: ``swe_mooncross``
    #[pyo3(text_signature = "(self, x2cross, jd_et, flags)")]
    fn mooncross(
        &self,
        py: Python<'_>,
        x2cross: f64,
        jd_et: f64,
        flags: &CalcFlags,
    ) -> PyResult<f64> {
        let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
        py.allow_threads(|| self.inner.mooncross(x2cross, jd_et, rust_flags))
            .map_err(|e| to_pyerr(py, e))
    }

    /// Moon longitude crossing (UT).
    ///
    /// Alias: ``swe_mooncross_ut``
    #[pyo3(text_signature = "(self, x2cross, jd_ut, flags)")]
    fn mooncross_ut(
        &self,
        py: Python<'_>,
        x2cross: f64,
        jd_ut: f64,
        flags: &CalcFlags,
    ) -> PyResult<f64> {
        let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
        py.allow_threads(|| self.inner.mooncross_ut(x2cross, jd_ut, rust_flags))
            .map_err(|e| to_pyerr(py, e))
    }

    /// Moon node crossing (TT).
    ///
    /// Alias: ``swe_mooncross_node``
    #[pyo3(text_signature = "(self, jd_et, flags)")]
    fn mooncross_node(
        &self,
        py: Python<'_>,
        jd_et: f64,
        flags: &CalcFlags,
    ) -> PyResult<crate::crossings::MoonCrossing> {
        let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
        py.allow_threads(|| self.inner.mooncross_node(jd_et, rust_flags))
            .map(crate::crossings::MoonCrossing::from)
            .map_err(|e| to_pyerr(py, e))
    }

    /// Moon node crossing (UT).
    ///
    /// Alias: ``swe_mooncross_node_ut``
    #[pyo3(text_signature = "(self, jd_ut, flags)")]
    fn mooncross_node_ut(
        &self,
        py: Python<'_>,
        jd_ut: f64,
        flags: &CalcFlags,
    ) -> PyResult<crate::crossings::MoonCrossing> {
        let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
        py.allow_threads(|| self.inner.mooncross_node_ut(jd_ut, rust_flags))
            .map(crate::crossings::MoonCrossing::from)
            .map_err(|e| to_pyerr(py, e))
    }

    /// Heliocentric longitude crossing (TT).
    ///
    /// Alias: ``swe_helio_cross``
    #[pyo3(text_signature = "(self, body, x2cross, jd_et, flags, dir)")]
    fn helio_cross(
        &self,
        py: Python<'_>,
        body: &Body,
        x2cross: f64,
        jd_et: f64,
        flags: &CalcFlags,
        dir: i32,
    ) -> PyResult<f64> {
        let rust_body = body.0;
        let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
        py.allow_threads(|| {
            self.inner
                .helio_cross(rust_body, x2cross, jd_et, rust_flags, dir)
        })
        .map_err(|e| to_pyerr(py, e))
    }

    /// Heliocentric longitude crossing (UT).
    ///
    /// Alias: ``swe_helio_cross_ut``
    #[pyo3(text_signature = "(self, body, x2cross, jd_ut, flags, dir)")]
    fn helio_cross_ut(
        &self,
        py: Python<'_>,
        body: &Body,
        x2cross: f64,
        jd_ut: f64,
        flags: &CalcFlags,
        dir: i32,
    ) -> PyResult<f64> {
        let rust_body = body.0;
        let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
        py.allow_threads(|| {
            self.inner
                .helio_cross_ut(rust_body, x2cross, jd_ut, rust_flags, dir)
        })
        .map_err(|e| to_pyerr(py, e))
    }

    /// Planetocentric position of body as seen from center.
    ///
    /// Swiss/JPL only (Moshier and body==center both error).
    ///
    /// Alias: ``swe_calc_pctr``
    #[pyo3(text_signature = "(self, jd_tt, body, center, flags)")]
    fn calc_pctr(
        &self,
        py: Python<'_>,
        jd_tt: f64,
        body: &Body,
        center: &Body,
        flags: &CalcFlags,
    ) -> PyResult<CalcResult> {
        let rust_body = body.0;
        let rust_center = center.0;
        let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
        py.allow_threads(|| {
            self.inner
                .calc_pctr(jd_tt, rust_body, rust_center, rust_flags)
        })
        .map(CalcResult::from)
        .map_err(|e| to_pyerr(py, e))
    }

    // -------------------------------------------------------------------
    // Fixed stars
    // -------------------------------------------------------------------

    /// Fixed-star position at ``jd_tt`` (TT).
    ///
    /// ``star`` is searched case-insensitively. Returns ``(canonical_name, CalcResult)``
    /// where canonical_name is ``"traditional,bayer"``.
    ///
    /// Alias: ``swe_fixstar2``
    #[pyo3(text_signature = "(self, star, jd_tt, flags)")]
    fn fixstar2(
        &self,
        py: Python<'_>,
        star: &str,
        jd_tt: f64,
        flags: &CalcFlags,
    ) -> PyResult<(String, CalcResult)> {
        let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
        py.allow_threads(|| self.inner.fixstar2(star, jd_tt, rust_flags))
            .map(|(name, cr)| (name, CalcResult::from(cr)))
            .map_err(|e| to_pyerr(py, e))
    }

    /// Same as :meth:`fixstar2` but with an explicit config override.
    #[pyo3(text_signature = "(self, star, jd_tt, flags, config)")]
    fn fixstar2_with_config(
        &self,
        py: Python<'_>,
        star: &str,
        jd_tt: f64,
        flags: &CalcFlags,
        config: &EphemerisConfig,
    ) -> PyResult<(String, CalcResult)> {
        let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
        let rust_config: swisseph::config::EphemerisConfig = config.into();
        py.allow_threads(|| {
            self.inner
                .fixstar2_with_config(star, jd_tt, rust_flags, &rust_config)
        })
        .map(|(name, cr)| (name, CalcResult::from(cr)))
        .map_err(|e| to_pyerr(py, e))
    }

    /// UT-based :meth:`fixstar2`.
    ///
    /// Alias: ``swe_fixstar2_ut``
    #[pyo3(text_signature = "(self, star, jd_ut, flags)")]
    fn fixstar2_ut(
        &self,
        py: Python<'_>,
        star: &str,
        jd_ut: f64,
        flags: &CalcFlags,
    ) -> PyResult<(String, CalcResult)> {
        let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
        py.allow_threads(|| self.inner.fixstar2_ut(star, jd_ut, rust_flags))
            .map(|(name, cr)| (name, CalcResult::from(cr)))
            .map_err(|e| to_pyerr(py, e))
    }

    /// Magnitude lookup for a star by name. Catalog file only.
    ///
    /// Returns ``(canonical_name, magnitude)``.
    ///
    /// Alias: ``swe_fixstar2_mag``
    #[pyo3(text_signature = "(self, star)")]
    fn fixstar2_mag(&self, py: Python<'_>, star: &str) -> PyResult<(String, f64)> {
        py.allow_threads(|| self.inner.fixstar2_mag(star))
            .map_err(|e| to_pyerr(py, e))
    }

    // -------------------------------------------------------------------
    // Ayanamsa
    // -------------------------------------------------------------------

    /// Ayanamsa (precession-corrected sidereal offset) at ``jd_tt`` (TT), degrees.
    /// Nutation is added unless ``NONUT`` is set in ``flags``.
    ///
    /// Alias: ``swe_get_ayanamsa_ex``
    #[pyo3(text_signature = "(self, jd_tt, flags)")]
    fn get_ayanamsa_ex(&self, py: Python<'_>, jd_tt: f64, flags: &CalcFlags) -> PyResult<f64> {
        let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
        py.allow_threads(|| self.inner.get_ayanamsa_ex(jd_tt, rust_flags))
            .map_err(|e| to_pyerr(py, e))
    }

    /// Same as :meth:`get_ayanamsa_ex` but with an explicit config override.
    #[pyo3(text_signature = "(self, jd_tt, flags, config)")]
    fn get_ayanamsa_ex_with_config(
        &self,
        py: Python<'_>,
        jd_tt: f64,
        flags: &CalcFlags,
        config: &EphemerisConfig,
    ) -> PyResult<f64> {
        let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
        let rust_config: swisseph::config::EphemerisConfig = config.into();
        py.allow_threads(|| {
            self.inner
                .get_ayanamsa_ex_with_config(jd_tt, rust_flags, &rust_config)
        })
        .map_err(|e| to_pyerr(py, e))
    }

    /// Ayanamsa at ``jd_ut`` (UT1), degrees. Nutation added unless ``NONUT`` is set.
    ///
    /// Alias: ``swe_get_ayanamsa_ex_ut``
    #[pyo3(text_signature = "(self, jd_ut, flags)")]
    fn get_ayanamsa_ut(&self, py: Python<'_>, jd_ut: f64, flags: &CalcFlags) -> PyResult<f64> {
        let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
        py.allow_threads(|| self.inner.get_ayanamsa_ut(jd_ut, rust_flags))
            .map_err(|e| to_pyerr(py, e))
    }

    /// Legacy ayanamsa accessor (no nutation) at ``jd_tt`` (TT), degrees.
    ///
    /// Alias: ``swe_get_ayanamsa``
    #[pyo3(text_signature = "(self, jd_tt)")]
    fn get_ayanamsa(&self, py: Python<'_>, jd_tt: f64) -> PyResult<f64> {
        py.allow_threads(|| self.inner.get_ayanamsa(jd_tt))
            .map_err(|e| to_pyerr(py, e))
    }

    // -------------------------------------------------------------------
    // Time methods
    // -------------------------------------------------------------------

    /// Equation of time at ``tjd_ut`` (UT1), returned in days.
    ///
    /// Alias: ``swe_time_equ``
    #[pyo3(text_signature = "(self, tjd_ut)")]
    fn time_equ(&self, py: Python<'_>, tjd_ut: f64) -> PyResult<f64> {
        py.allow_threads(|| self.inner.time_equ(tjd_ut))
            .map_err(|e| to_pyerr(py, e))
    }

    /// Convert Local Mean Time to Local Apparent Time.
    ///
    /// Alias: ``swe_lmt_to_lat``
    #[pyo3(text_signature = "(self, tjd_lmt, geolon)")]
    fn lmt_to_lat(&self, py: Python<'_>, tjd_lmt: f64, geolon: f64) -> PyResult<f64> {
        py.allow_threads(|| self.inner.lmt_to_lat(tjd_lmt, geolon))
            .map_err(|e| to_pyerr(py, e))
    }

    /// Convert Local Apparent Time to Local Mean Time.
    ///
    /// Alias: ``swe_lat_to_lmt``
    #[pyo3(text_signature = "(self, tjd_lat, geolon)")]
    fn lat_to_lmt(&self, py: Python<'_>, tjd_lat: f64, geolon: f64) -> PyResult<f64> {
        py.allow_threads(|| self.inner.lat_to_lmt(tjd_lat, geolon))
            .map_err(|e| to_pyerr(py, e))
    }

    // -------------------------------------------------------------------
    // Azalt
    // -------------------------------------------------------------------

    /// Ecliptic/equatorial → horizontal coordinates at ``tjd_ut`` (UT).
    ///
    /// Returns ``(azimuth, true_alt, apparent_alt)`` in degrees.
    ///
    /// Alias: ``swe_azalt``
    #[pyo3(text_signature = "(self, tjd_ut, dir, geopos, atpress, attemp, lapse_rate, xin)")]
    #[allow(clippy::too_many_arguments)]
    fn azalt(
        &self,
        py: Python<'_>,
        tjd_ut: f64,
        dir: &crate::types::AzAltDir,
        geopos: [f64; 3],
        atpress: f64,
        attemp: f64,
        lapse_rate: f64,
        xin: [f64; 2],
    ) -> (f64, f64, f64) {
        let rust_dir = dir.0;
        let r = py.allow_threads(|| {
            self.inner
                .azalt(tjd_ut, rust_dir, geopos, atpress, attemp, lapse_rate, xin)
        });
        (r[0], r[1], r[2])
    }

    /// Horizontal → ecliptic/equatorial coordinates at ``tjd_ut`` (UT).
    ///
    /// Returns ``(lon_or_ra, lat_or_dec)`` in degrees.
    ///
    /// Alias: ``swe_azalt_rev``
    #[pyo3(text_signature = "(self, tjd_ut, dir, geopos, xin)")]
    fn azalt_rev(
        &self,
        py: Python<'_>,
        tjd_ut: f64,
        dir: &crate::types::HorDir,
        geopos: [f64; 3],
        xin: [f64; 2],
    ) -> (f64, f64) {
        let rust_dir = dir.0;
        let r = py.allow_threads(|| self.inner.azalt_rev(tjd_ut, rust_dir, geopos, xin));
        (r[0], r[1])
    }

    // -------------------------------------------------------------------
    // Phenomena & orbital
    // -------------------------------------------------------------------

    /// Planetary phenomena at ``tjd_et`` (TT): phase angle, phase,
    /// elongation, apparent diameter/magnitude, horizontal parallax.
    ///
    /// Alias: ``swe_pheno``
    #[pyo3(text_signature = "(self, tjd_et, body, flags)")]
    fn pheno(
        &self,
        py: Python<'_>,
        tjd_et: f64,
        body: &Body,
        flags: &CalcFlags,
    ) -> PyResult<Phenomena> {
        let rust_body = body.0;
        let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
        py.allow_threads(|| self.inner.pheno(tjd_et, rust_body, rust_flags))
            .map(Phenomena::from)
            .map_err(|e| to_pyerr(py, e))
    }

    /// Same as :meth:`pheno` but with an explicit config override.
    #[pyo3(text_signature = "(self, tjd_et, body, flags, config)")]
    fn pheno_with_config(
        &self,
        py: Python<'_>,
        tjd_et: f64,
        body: &Body,
        flags: &CalcFlags,
        config: &EphemerisConfig,
    ) -> PyResult<Phenomena> {
        let rust_body = body.0;
        let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
        let rust_config: swisseph::config::EphemerisConfig = config.into();
        py.allow_threads(|| {
            self.inner
                .pheno_with_config(tjd_et, rust_body, rust_flags, &rust_config)
        })
        .map(Phenomena::from)
        .map_err(|e| to_pyerr(py, e))
    }

    /// UT-based :meth:`pheno`.
    ///
    /// Alias: ``swe_pheno_ut``
    #[pyo3(text_signature = "(self, tjd_ut, body, flags)")]
    fn pheno_ut(
        &self,
        py: Python<'_>,
        tjd_ut: f64,
        body: &Body,
        flags: &CalcFlags,
    ) -> PyResult<Phenomena> {
        let rust_body = body.0;
        let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
        py.allow_threads(|| self.inner.pheno_ut(tjd_ut, rust_body, rust_flags))
            .map(Phenomena::from)
            .map_err(|e| to_pyerr(py, e))
    }

    /// UT-based :meth:`pheno_with_config`.
    #[pyo3(text_signature = "(self, tjd_ut, body, flags, config)")]
    fn pheno_ut_with_config(
        &self,
        py: Python<'_>,
        tjd_ut: f64,
        body: &Body,
        flags: &CalcFlags,
        config: &EphemerisConfig,
    ) -> PyResult<Phenomena> {
        let rust_body = body.0;
        let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
        let rust_config: swisseph::config::EphemerisConfig = config.into();
        py.allow_threads(|| {
            self.inner
                .pheno_ut_with_config(tjd_ut, rust_body, rust_flags, &rust_config)
        })
        .map(Phenomena::from)
        .map_err(|e| to_pyerr(py, e))
    }

    /// Nodes and apsides at ``tjd_et`` (TT).
    ///
    /// Alias: ``swe_nod_aps``
    #[pyo3(text_signature = "(self, tjd_et, body, flags, method)")]
    fn nod_aps(
        &self,
        py: Python<'_>,
        tjd_et: f64,
        body: &Body,
        flags: &CalcFlags,
        method: &NodApsMethod,
    ) -> PyResult<NodesApsides> {
        let rust_body = body.0;
        let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
        let rust_method = swisseph::NodApsMethod::from_bits_retain(method.0);
        py.allow_threads(|| {
            self.inner
                .nod_aps(tjd_et, rust_body, rust_flags, rust_method)
        })
        .map(NodesApsides::from)
        .map_err(|e| to_pyerr(py, e))
    }

    /// UT-based :meth:`nod_aps`.
    ///
    /// Alias: ``swe_nod_aps_ut``
    #[pyo3(text_signature = "(self, tjd_ut, body, flags, method)")]
    fn nod_aps_ut(
        &self,
        py: Python<'_>,
        tjd_ut: f64,
        body: &Body,
        flags: &CalcFlags,
        method: &NodApsMethod,
    ) -> PyResult<NodesApsides> {
        let rust_body = body.0;
        let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
        let rust_method = swisseph::NodApsMethod::from_bits_retain(method.0);
        py.allow_threads(|| {
            self.inner
                .nod_aps_ut(tjd_ut, rust_body, rust_flags, rust_method)
        })
        .map(NodesApsides::from)
        .map_err(|e| to_pyerr(py, e))
    }

    /// Osculating (Keplerian) orbital elements at ``tjd_et`` (TT).
    ///
    /// Rejects Sun, lunar nodes, apsides. Note: ``CalcFlags.TOPOCTR`` is
    /// bit-aliased as ``ORBEL_AA`` here (sum masses inside the orbit).
    ///
    /// Alias: ``swe_get_orbital_elements``
    #[pyo3(text_signature = "(self, tjd_et, body, flags)")]
    fn get_orbital_elements(
        &self,
        py: Python<'_>,
        tjd_et: f64,
        body: &Body,
        flags: &CalcFlags,
    ) -> PyResult<OrbitalElements> {
        let rust_body = body.0;
        let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
        py.allow_threads(|| {
            self.inner
                .get_orbital_elements(tjd_et, rust_body, rust_flags)
        })
        .map(OrbitalElements::from)
        .map_err(|e| to_pyerr(py, e))
    }

    /// Maximum, minimum, and current true distance at ``tjd_et`` (TT), AU.
    ///
    /// Returns ``(dmax, dmin, dtrue)``.
    ///
    /// Alias: ``swe_orbit_max_min_true_distance``
    #[pyo3(text_signature = "(self, tjd_et, body, flags)")]
    fn orbit_max_min_true_distance(
        &self,
        py: Python<'_>,
        tjd_et: f64,
        body: &Body,
        flags: &CalcFlags,
    ) -> PyResult<(f64, f64, f64)> {
        let rust_body = body.0;
        let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
        py.allow_threads(|| {
            self.inner
                .orbit_max_min_true_distance(tjd_et, rust_body, rust_flags)
        })
        .map_err(|e| to_pyerr(py, e))
    }

    // -------------------------------------------------------------------
    // Heliacal
    // -------------------------------------------------------------------

    /// Limiting visual magnitude of an object at ``tjd_ut`` (UT1).
    ///
    /// Alias: ``swe_vis_limit_mag``
    #[pyo3(text_signature = "(self, tjd_ut, dgeo, datm, dobs, object_name, epheflag, helflag)")]
    #[allow(clippy::too_many_arguments)]
    fn vis_limit_mag(
        &self,
        py: Python<'_>,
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
            self.inner.vis_limit_mag(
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
    #[pyo3(
        text_signature = "(self, tjd_ut, dgeo, datm, dobs, helflag, mag, azi_obj, alt_obj, azi_sun, azi_moon, alt_moon)"
    )]
    #[allow(clippy::too_many_arguments)]
    fn topo_arcus_visionis(
        &self,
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
        py.allow_threads(|| {
            self.inner.topo_arcus_visionis(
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
        })
        .map_err(|e| to_pyerr(py, e))
    }

    /// Heliacal angle (optimal altitude / arcus visionis) at ``tjd_ut`` (UT1).
    ///
    /// Alias: ``swe_heliacal_angle``
    #[pyo3(
        text_signature = "(self, tjd_ut, dgeo, datm, dobs, helflag, mag, azi_obj, azi_sun, azi_moon, alt_moon)"
    )]
    #[allow(clippy::too_many_arguments)]
    fn heliacal_angle(
        &self,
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
        py.allow_threads(|| {
            self.inner.heliacal_angle(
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
        })
        .map(HeliacalAngleResult::from)
        .map_err(|e| to_pyerr(py, e))
    }

    /// Heliacal phenomena report at ``tjd_ut`` (UT1).
    ///
    /// Alias: ``swe_heliacal_pheno_ut``
    #[pyo3(
        text_signature = "(self, tjd_ut, dgeo, datm, dobs, object_name, event, epheflag, helflag)"
    )]
    #[allow(clippy::too_many_arguments)]
    fn heliacal_pheno_ut(
        &self,
        py: Python<'_>,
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
            self.inner.heliacal_pheno_ut(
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

    /// Find the next heliacal event after ``tjd_start_ut`` (UT1).
    ///
    /// Alias: ``swe_heliacal_ut``
    #[pyo3(
        text_signature = "(self, tjd_start_ut, dgeo, datm, dobs, object_name, event, epheflag, helflag)"
    )]
    #[allow(clippy::too_many_arguments)]
    fn heliacal_ut(
        &self,
        py: Python<'_>,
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
            self.inner.heliacal_ut(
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

    fn __repr__(&self) -> String {
        format!(
            "Ephemeris(source={})",
            crate::types::EphemerisSource(self.inner.config().ephemeris_source),
        )
    }
}

// ---------------------------------------------------------------------------
// Module registration
// ---------------------------------------------------------------------------

pub fn register(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_class::<CalcResult>()?;
    m.add_class::<Ephemeris>()?;
    m.add_class::<RiseSetResult>()?;
    Ok(())
}
