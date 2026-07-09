use pyo3::prelude::*;

use crate::config::EphemerisConfig;
use crate::errors::to_pyerr;
use crate::flags::CalcFlags;
use crate::types::{Body, FileData, FileDataKind};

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
    inner: swisseph::Ephemeris,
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

    fn get_planet_name(&self, py: Python<'_>, body: &Body) -> String {
        let rust_body = body.0;
        py.allow_threads(|| self.inner.get_planet_name(rust_body))
    }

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
    Ok(())
}
