// SPDX-License-Identifier: AGPL-3.0-or-later
// Copyright (C) 2026 Ninth House Studios

use std::path::PathBuf;

use pyo3::prelude::*;

use crate::errors::to_pyerr;

// ---------------------------------------------------------------------------
// Star
// ---------------------------------------------------------------------------

#[pyclass(frozen, get_all, module = "swisseph_rs.stars")]
#[derive(Clone)]
pub struct Star {
    pub name: String,
    pub bayer: String,
    pub skey: String,
    pub epoch: f64,
    pub ra: f64,
    pub de: f64,
    pub ramot: f64,
    pub demot: f64,
    pub radvel: f64,
    pub parall: f64,
    pub mag: f64,
}

#[pymethods]
impl Star {
    fn __repr__(&self) -> String {
        if self.name.is_empty() {
            format!("Star(bayer='{}', mag={:.2})", self.bayer, self.mag)
        } else {
            format!(
                "Star(name='{}', bayer='{}', mag={:.2})",
                self.name, self.bayer, self.mag,
            )
        }
    }
}

impl From<swisseph::stars::Star> for Star {
    fn from(s: swisseph::stars::Star) -> Self {
        Self {
            name: s.name,
            bayer: s.bayer,
            skey: s.skey,
            epoch: s.epoch,
            ra: s.ra,
            de: s.de,
            ramot: s.ramot,
            demot: s.demot,
            radvel: s.radvel,
            parall: s.parall,
            mag: s.mag,
        }
    }
}

// ---------------------------------------------------------------------------
// StarCatalog
// ---------------------------------------------------------------------------

#[pyclass(frozen, module = "swisseph_rs.stars")]
pub struct StarCatalog {
    inner: swisseph::stars::StarCatalog,
}

#[pymethods]
impl StarCatalog {
    #[getter]
    fn bayer_records(&self) -> Vec<Star> {
        self.inner
            .bayer_records
            .iter()
            .cloned()
            .map(Star::from)
            .collect()
    }

    #[getter]
    fn named_records(&self) -> Vec<Star> {
        self.inner
            .named_records
            .iter()
            .cloned()
            .map(Star::from)
            .collect()
    }

    fn n_real(&self) -> usize {
        self.inner.n_real()
    }

    fn n_named(&self) -> usize {
        self.inner.n_named()
    }

    #[pyo3(text_signature = "(self, input)")]
    fn search(&self, py: Python<'_>, input: &str) -> PyResult<Star> {
        self.inner
            .search(input)
            .map(Star::from)
            .map_err(|e| to_pyerr(py, e))
    }

    fn __repr__(&self) -> String {
        format!(
            "StarCatalog(n_real={}, n_named={})",
            self.inner.n_real(),
            self.inner.n_named(),
        )
    }
}

impl From<swisseph::stars::StarCatalog> for StarCatalog {
    fn from(c: swisseph::stars::StarCatalog) -> Self {
        Self { inner: c }
    }
}

// ---------------------------------------------------------------------------
// Free functions
// ---------------------------------------------------------------------------

#[pyfunction]
#[pyo3(text_signature = "(input)")]
fn builtin_star(input: &str) -> Option<Star> {
    swisseph::stars::builtin_star(input, swisseph::config::Se2Semantics::default()).map(Star::from)
}

#[pyfunction]
#[pyo3(text_signature = "(ephe_path=None)")]
#[pyo3(signature = (ephe_path=None))]
fn load_catalog(py: Python<'_>, ephe_path: Option<PathBuf>) -> StarCatalog {
    py.allow_threads(|| swisseph::stars::load_catalog(ephe_path.as_deref()))
        .into()
}

// ---------------------------------------------------------------------------
// Module registration
// ---------------------------------------------------------------------------

pub fn register(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_class::<Star>()?;
    m.add_class::<StarCatalog>()?;
    m.add_function(wrap_pyfunction!(builtin_star, m)?)?;
    m.add_function(wrap_pyfunction!(load_catalog, m)?)?;
    Ok(())
}
