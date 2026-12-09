// SPDX-License-Identifier: AGPL-3.0-or-later
// Copyright (C) 2026 Ninth House Studios

use pyo3::prelude::*;

use crate::config::AstroModels;
use crate::errors::to_pyerr;
use crate::types::HouseSystem;

// ---------------------------------------------------------------------------
// AscMc
// ---------------------------------------------------------------------------

#[pyclass(frozen, get_all, module = "swisseph_rs.houses")]
#[derive(Clone)]
pub struct AscMc {
    pub ascendant: f64,
    pub mc: f64,
    pub armc: f64,
    pub vertex: f64,
    pub equatorial_ascendant: f64,
    pub coascendant_koch: f64,
    pub coascendant_munkasey: f64,
    pub polar_ascendant: f64,
}

#[pymethods]
impl AscMc {
    fn as_array(&self) -> [f64; 8] {
        [
            self.ascendant,
            self.mc,
            self.armc,
            self.vertex,
            self.equatorial_ascendant,
            self.coascendant_koch,
            self.coascendant_munkasey,
            self.polar_ascendant,
        ]
    }

    fn __repr__(&self) -> String {
        format!(
            "AscMc(ascendant={:.6}, mc={:.6}, armc={:.6}, vertex={:.6})",
            self.ascendant, self.mc, self.armc, self.vertex,
        )
    }
}

impl From<swisseph::houses::AscMc> for AscMc {
    fn from(a: swisseph::houses::AscMc) -> Self {
        Self {
            ascendant: a.ascendant,
            mc: a.mc,
            armc: a.armc,
            vertex: a.vertex,
            equatorial_ascendant: a.equatorial_ascendant,
            coascendant_koch: a.coascendant_koch,
            coascendant_munkasey: a.coascendant_munkasey,
            polar_ascendant: a.polar_ascendant,
        }
    }
}

// ---------------------------------------------------------------------------
// HouseResult
// ---------------------------------------------------------------------------

#[pyclass(frozen, module = "swisseph_rs.houses")]
pub struct HouseResult {
    cusps: Vec<f64>,
    cusp_speeds: Vec<f64>,
    #[pyo3(get)]
    ascmc: AscMc,
    #[pyo3(get)]
    ascmc_speeds: AscMc,
}

#[pymethods]
impl HouseResult {
    #[getter]
    fn cusps(&self) -> Vec<f64> {
        self.cusps.clone()
    }

    #[getter]
    fn cusp_speeds(&self) -> Vec<f64> {
        self.cusp_speeds.clone()
    }

    fn __repr__(&self) -> String {
        format!(
            "HouseResult(ascmc={}, cusps[1]={:.6})",
            self.ascmc.__repr__(),
            self.cusps.get(1).unwrap_or(&0.0),
        )
    }
}

impl From<swisseph::houses::HouseResult> for HouseResult {
    fn from(r: swisseph::houses::HouseResult) -> Self {
        Self {
            cusps: r.cusps.to_vec(),
            cusp_speeds: r.cusp_speeds.to_vec(),
            ascmc: AscMc::from(r.ascmc),
            ascmc_speeds: AscMc::from(r.ascmc_speeds),
        }
    }
}

// ---------------------------------------------------------------------------
// Free functions
// ---------------------------------------------------------------------------

/// Compute house cusps from ARMC (no Ephemeris needed).
///
/// Alias: ``swe_houses_armc_ex2``
#[pyfunction]
#[pyo3(signature = (armc, geolat, eps, hsys, sundec=None))]
fn houses_armc(
    py: Python<'_>,
    armc: f64,
    geolat: f64,
    eps: f64,
    hsys: &HouseSystem,
    sundec: Option<f64>,
) -> PyResult<HouseResult> {
    swisseph::houses::houses_armc(armc, geolat, eps, hsys.0, sundec)
        .map(HouseResult::from)
        .map_err(|e| to_pyerr(py, e))
}

/// Tropical houses via houses_armc, then shift by ayanamsa.
#[pyfunction]
#[pyo3(text_signature = "(armc, geolat, eps, hsys, sundec, ayanamsa, ayanamsa_rate)")]
#[expect(
    clippy::too_many_arguments,
    reason = "mirrors swisseph::houses::sidereal_houses_trad"
)]
fn sidereal_houses_trad(
    py: Python<'_>,
    armc: f64,
    geolat: f64,
    eps: f64,
    hsys: &HouseSystem,
    sundec: Option<f64>,
    ayanamsa: f64,
    ayanamsa_rate: f64,
) -> PyResult<HouseResult> {
    swisseph::houses::sidereal_houses_trad(
        armc,
        geolat,
        eps,
        hsys.0,
        sundec,
        ayanamsa,
        ayanamsa_rate,
    )
    .map(HouseResult::from)
    .map_err(|e| to_pyerr(py, e))
}

/// Sidereal houses projected onto the ecliptic of the ayanamsa epoch.
#[pyfunction]
#[pyo3(text_signature = "(tjde, nonut, armc, eps, nutlo, lat, hsys, sundec, t0, ayan_t0, models)")]
#[allow(clippy::too_many_arguments)]
fn sidereal_houses_ecl_t0(
    py: Python<'_>,
    tjde: f64,
    nonut: bool,
    armc: f64,
    eps: f64,
    nutlo: [f64; 2],
    lat: f64,
    hsys: &HouseSystem,
    sundec: Option<f64>,
    t0: f64,
    ayan_t0: f64,
    models: &AstroModels,
) -> PyResult<HouseResult> {
    let rust_models: swisseph::types::AstroModels = models.into();
    swisseph::houses::sidereal_houses_ecl_t0(
        tjde,
        nonut,
        armc,
        eps,
        nutlo,
        lat,
        hsys.0,
        sundec,
        t0,
        ayan_t0,
        &rust_models,
        // 2.10.04 compat switches are #[doc(hidden)] upstream with no semver
        // guarantee; Python always gets SE3 semantics.
        swisseph::config::Se2Semantics::default(),
    )
    .map(HouseResult::from)
    .map_err(|e| to_pyerr(py, e))
}

/// Sidereal houses projected onto the solar-system invariable plane.
#[pyfunction]
#[pyo3(text_signature = "(tjde, nonut, armc, eps, nutlo, lat, hsys, sundec, t0, ayan_t0, models)")]
#[allow(clippy::too_many_arguments)]
fn sidereal_houses_ssypl(
    py: Python<'_>,
    tjde: f64,
    nonut: bool,
    armc: f64,
    eps: f64,
    nutlo: [f64; 2],
    lat: f64,
    hsys: &HouseSystem,
    sundec: Option<f64>,
    t0: f64,
    ayan_t0: f64,
    models: &AstroModels,
) -> PyResult<HouseResult> {
    let rust_models: swisseph::types::AstroModels = models.into();
    swisseph::houses::sidereal_houses_ssypl(
        tjde,
        nonut,
        armc,
        eps,
        nutlo,
        lat,
        hsys.0,
        sundec,
        t0,
        ayan_t0,
        &rust_models,
        // 2.10.04 compat switches are #[doc(hidden)] upstream with no semver
        // guarantee; Python always gets SE3 semantics.
        swisseph::config::Se2Semantics::default(),
    )
    .map(HouseResult::from)
    .map_err(|e| to_pyerr(py, e))
}

/// Continuous house position (1.0..13.0) for a given ecliptic point.
///
/// Alias: ``swe_house_pos``
#[pyfunction]
#[pyo3(signature = (armc, geolat, eps, hsys, xpin, sundec=None))]
fn house_pos(
    py: Python<'_>,
    armc: f64,
    geolat: f64,
    eps: f64,
    hsys: &HouseSystem,
    xpin: [f64; 2],
    sundec: Option<f64>,
) -> PyResult<f64> {
    swisseph::houses::house_pos(armc, geolat, eps, hsys.0, xpin, sundec)
        .map_err(|e| to_pyerr(py, e))
}

// ---------------------------------------------------------------------------
// Module registration
// ---------------------------------------------------------------------------

pub fn register(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_class::<AscMc>()?;
    m.add_class::<HouseResult>()?;
    m.add_function(wrap_pyfunction!(houses_armc, m)?)?;
    m.add_function(wrap_pyfunction!(sidereal_houses_trad, m)?)?;
    m.add_function(wrap_pyfunction!(sidereal_houses_ecl_t0, m)?)?;
    m.add_function(wrap_pyfunction!(sidereal_houses_ssypl, m)?)?;
    m.add_function(wrap_pyfunction!(house_pos, m)?)?;
    Ok(())
}
