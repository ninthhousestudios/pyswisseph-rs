// SPDX-License-Identifier: AGPL-3.0-or-later
// Copyright (C) 2026 Ninth House Studios

use std::path::PathBuf;

use pyo3::prelude::*;

use crate::flags::SiderealBits;
use crate::types::{
    BiasModel, DeltaTModel, EphemerisSource, JplHorMode, JplHoraMode, NutationModel,
    PrecessionModel, SiderealMode, SiderealTimeModel,
};

fn pathbuf_to_pypath<'py>(py: Python<'py>, p: &std::path::Path) -> PyResult<Bound<'py, PyAny>> {
    py.import("pathlib")?
        .getattr("Path")?
        .call1((p.to_string_lossy().as_ref(),))
}

// ---------------------------------------------------------------------------
// TopoPosition
// ---------------------------------------------------------------------------

#[pyclass(frozen, get_all)]
#[derive(Clone)]
pub struct TopoPosition {
    pub longitude: f64,
    pub latitude: f64,
    pub altitude: f64,
}

#[pymethods]
impl TopoPosition {
    #[new]
    #[pyo3(signature = (*, longitude, latitude, altitude))]
    fn py_new(longitude: f64, latitude: f64, altitude: f64) -> Self {
        Self {
            longitude,
            latitude,
            altitude,
        }
    }

    fn __repr__(&self) -> String {
        self.to_string()
    }
}

impl std::fmt::Display for TopoPosition {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        write!(
            f,
            "TopoPosition(longitude={}, latitude={}, altitude={})",
            self.longitude, self.latitude, self.altitude
        )
    }
}

impl From<swisseph::config::TopoPosition> for TopoPosition {
    fn from(t: swisseph::config::TopoPosition) -> Self {
        Self {
            longitude: t.longitude,
            latitude: t.latitude,
            altitude: t.altitude,
        }
    }
}

impl From<&TopoPosition> for swisseph::config::TopoPosition {
    fn from(t: &TopoPosition) -> Self {
        Self {
            longitude: t.longitude,
            latitude: t.latitude,
            altitude: t.altitude,
        }
    }
}

// ---------------------------------------------------------------------------
// AstroModels
// ---------------------------------------------------------------------------

#[pyclass(frozen, get_all)]
#[derive(Clone)]
pub struct AstroModels {
    pub delta_t: DeltaTModel,
    pub prec_longterm: PrecessionModel,
    pub prec_shortterm: PrecessionModel,
    pub nutation: NutationModel,
    pub bias: BiasModel,
    pub jplhor_mode: JplHorMode,
    pub jplhora_mode: JplHoraMode,
    pub sidereal_time: SiderealTimeModel,
}

#[pymethods]
impl AstroModels {
    #[new]
    #[pyo3(signature = (
        *,
        delta_t = None,
        prec_longterm = None,
        prec_shortterm = None,
        nutation = None,
        bias = None,
        jplhor_mode = None,
        jplhora_mode = None,
        sidereal_time = None,
    ))]
    #[allow(clippy::too_many_arguments)]
    fn py_new(
        delta_t: Option<DeltaTModel>,
        prec_longterm: Option<PrecessionModel>,
        prec_shortterm: Option<PrecessionModel>,
        nutation: Option<NutationModel>,
        bias: Option<BiasModel>,
        jplhor_mode: Option<JplHorMode>,
        jplhora_mode: Option<JplHoraMode>,
        sidereal_time: Option<SiderealTimeModel>,
    ) -> Self {
        let d = swisseph::types::AstroModels::default();
        Self {
            delta_t: delta_t.unwrap_or(DeltaTModel(d.delta_t)),
            prec_longterm: prec_longterm.unwrap_or(PrecessionModel(d.prec_longterm)),
            prec_shortterm: prec_shortterm.unwrap_or(PrecessionModel(d.prec_shortterm)),
            nutation: nutation.unwrap_or(NutationModel(d.nutation)),
            bias: bias.unwrap_or(BiasModel(d.bias)),
            jplhor_mode: jplhor_mode.unwrap_or(JplHorMode(d.jplhor_mode)),
            jplhora_mode: jplhora_mode.unwrap_or(JplHoraMode(d.jplhora_mode)),
            sidereal_time: sidereal_time.unwrap_or(SiderealTimeModel(d.sidereal_time)),
        }
    }

    fn __repr__(&self) -> String {
        self.to_string()
    }
}

impl std::fmt::Display for AstroModels {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        write!(
            f,
            "AstroModels(delta_t={}, prec_longterm={}, prec_shortterm={}, nutation={}, bias={}, jplhor_mode={}, jplhora_mode={}, sidereal_time={})",
            self.delta_t,
            self.prec_longterm,
            self.prec_shortterm,
            self.nutation,
            self.bias,
            self.jplhor_mode,
            self.jplhora_mode,
            self.sidereal_time,
        )
    }
}

impl From<swisseph::types::AstroModels> for AstroModels {
    fn from(a: swisseph::types::AstroModels) -> Self {
        Self {
            delta_t: DeltaTModel(a.delta_t),
            prec_longterm: PrecessionModel(a.prec_longterm),
            prec_shortterm: PrecessionModel(a.prec_shortterm),
            nutation: NutationModel(a.nutation),
            bias: BiasModel(a.bias),
            jplhor_mode: JplHorMode(a.jplhor_mode),
            jplhora_mode: JplHoraMode(a.jplhora_mode),
            sidereal_time: SiderealTimeModel(a.sidereal_time),
        }
    }
}

impl From<&AstroModels> for swisseph::types::AstroModels {
    fn from(a: &AstroModels) -> Self {
        Self {
            delta_t: a.delta_t.0,
            prec_longterm: a.prec_longterm.0,
            prec_shortterm: a.prec_shortterm.0,
            nutation: a.nutation.0,
            bias: a.bias.0,
            jplhor_mode: a.jplhor_mode.0,
            jplhora_mode: a.jplhora_mode.0,
            sidereal_time: a.sidereal_time.0,
        }
    }
}

// ---------------------------------------------------------------------------
// DeltaTTable
// ---------------------------------------------------------------------------

/// The base table a delta-T file is applied over: the caller's, else the
/// built-in SE3 yearly table (what `Ephemeris::new` uses).
fn base_table(base: Option<&[f64]>) -> &[f64] {
    base.unwrap_or(&swisseph::deltat::data::DT)
}

/// External yearly delta-T table (seconds, index 0 = 1620), parsed from
/// ``swe_deltat.txt`` / ``sedeltat.txt``. Immutable; cheap to clone (the Rust
/// side shares the values behind an ``Arc``).
#[pyclass(frozen, eq)]
#[derive(Clone, PartialEq)]
pub struct DeltaTTable(pub swisseph::deltat::table::DeltaTTable);

#[pymethods]
impl DeltaTTable {
    /// Load ``swe_deltat.txt`` (else ``sedeltat.txt``) from ``dir`` over the
    /// yearly table ``base`` (index 0 = 1620; ``None`` = the built-in SE3 table).
    /// ``None`` when neither file can be read.
    #[staticmethod]
    #[pyo3(signature = (dir, base=None))]
    fn load(py: Python<'_>, dir: PathBuf, base: Option<Vec<f64>>) -> Option<Self> {
        py.allow_threads(|| {
            swisseph::deltat::table::DeltaTTable::load(&dir, base_table(base.as_deref()))
        })
        .map(Self)
    }

    /// Apply a delta-T file's contents over the yearly table ``base``
    /// (index 0 = 1620; ``None`` = the built-in SE3 table), as C ``init_dt``.
    #[staticmethod]
    #[pyo3(signature = (contents, base=None))]
    fn parse(contents: &[u8], base: Option<Vec<f64>>) -> Self {
        Self(swisseph::deltat::table::DeltaTTable::parse(
            contents,
            base_table(base.as_deref()),
        ))
    }

    /// Yearly delta-T values in seconds, index 0 = 1620.
    fn values(&self) -> Vec<f64> {
        self.0.values().to_vec()
    }

    fn __hash__(&self) -> u64 {
        use std::hash::{Hash, Hasher};
        let mut h = std::collections::hash_map::DefaultHasher::new();
        for v in self.0.values() {
            // Normalise -0.0 so hash agrees with f64 `==` (0.0 == -0.0).
            let v = if *v == 0.0 { 0.0 } else { *v };
            v.to_bits().hash(&mut h);
        }
        h.finish()
    }

    fn __repr__(&self) -> String {
        self.to_string()
    }
}

impl std::fmt::Display for DeltaTTable {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        let n = self.0.values().len();
        let end_year = 1620 + n.saturating_sub(1);
        write!(f, "DeltaTTable(years=1620..={end_year})")
    }
}

// ---------------------------------------------------------------------------
// EphemerisConfig
// ---------------------------------------------------------------------------

/// Default `ephemeris_source` (CONTEXT.md deviation 8).
///
/// With the SE3 built-in ephemeris compiled in, default to Swiss, as C SE3
/// does (it treats SEFLG_MOSEPH as the Swiss Ephemeris and reads the built-in
/// data when no files are found). Without it, keep the crate default.
fn default_source(d: &swisseph::config::EphemerisConfig) -> EphemerisSource {
    if cfg!(feature = "embedded-ephe") {
        EphemerisSource(swisseph::types::EphemerisSource::Swiss)
    } else {
        EphemerisSource(d.ephemeris_source)
    }
}

#[pyclass(frozen)]
#[derive(Clone)]
pub struct EphemerisConfig {
    #[pyo3(get)]
    ephemeris_source: EphemerisSource,
    ephe_path: Option<PathBuf>,
    #[pyo3(get)]
    jpl_filename: Option<String>,
    #[pyo3(get)]
    sidereal_mode: Option<SiderealMode>,
    #[pyo3(get)]
    sidereal_t0: f64,
    #[pyo3(get)]
    sidereal_ayan_t0: f64,
    #[pyo3(get)]
    sidereal_bits: SiderealBits,
    #[pyo3(get)]
    sidereal_t0_is_ut: bool,
    #[pyo3(get)]
    topographic: Option<TopoPosition>,
    #[pyo3(get)]
    astro_models: AstroModels,
    #[pyo3(get)]
    tidal_acceleration: Option<f64>,
    #[pyo3(get)]
    delta_t_userdef: Option<f64>,
    #[pyo3(get)]
    delta_t_table: Option<DeltaTTable>,
    #[pyo3(get)]
    asteroid_numbers: Vec<i32>,
    #[pyo3(get)]
    planet_moon_numbers: Vec<i32>,
}

#[pymethods]
impl EphemerisConfig {
    #[new]
    #[pyo3(signature = (
        *,
        ephemeris_source = None,
        ephe_path = None,
        jpl_filename = None,
        sidereal_mode = None,
        sidereal_t0 = 0.0,
        sidereal_ayan_t0 = 0.0,
        sidereal_bits = None,
        sidereal_t0_is_ut = false,
        topographic = None,
        astro_models = None,
        tidal_acceleration = None,
        delta_t_userdef = None,
        delta_t_table = None,
        asteroid_numbers = Vec::new(),
        planet_moon_numbers = Vec::new(),
    ))]
    #[allow(clippy::too_many_arguments)]
    fn py_new(
        ephemeris_source: Option<EphemerisSource>,
        ephe_path: Option<PathBuf>,
        jpl_filename: Option<String>,
        sidereal_mode: Option<SiderealMode>,
        sidereal_t0: f64,
        sidereal_ayan_t0: f64,
        sidereal_bits: Option<SiderealBits>,
        sidereal_t0_is_ut: bool,
        topographic: Option<TopoPosition>,
        astro_models: Option<AstroModels>,
        tidal_acceleration: Option<f64>,
        delta_t_userdef: Option<f64>,
        delta_t_table: Option<DeltaTTable>,
        asteroid_numbers: Vec<i32>,
        planet_moon_numbers: Vec<i32>,
    ) -> Self {
        let d = swisseph::config::EphemerisConfig::default();

        // When a sidereal mode is set, populate t0/ayan_t0/t0_is_ut from the
        // mode's lookup table (mirroring set_sidereal_mode in the Rust crate).
        // The user's sidereal_t0/ayan_t0 are forwarded so that user-defined
        // mode 255 still works, and set_sidereal_mode handles the dispatch.
        let (sid_t0, sid_ayan_t0, sid_t0_is_ut, sid_bits) = if let Some(mode) = sidereal_mode {
            let mut tmp = swisseph::config::EphemerisConfig::default();
            let bits_int = sidereal_bits.map_or(0, |b| b.0);
            tmp.set_sidereal_mode(
                mode.0 as i32 | bits_int as i32,
                sidereal_t0,
                sidereal_ayan_t0,
            );
            (
                tmp.sidereal_t0,
                tmp.sidereal_ayan_t0,
                tmp.sidereal_t0_is_ut,
                SiderealBits(tmp.sidereal_bits.bits()),
            )
        } else {
            (
                sidereal_t0,
                sidereal_ayan_t0,
                sidereal_t0_is_ut,
                sidereal_bits.unwrap_or(SiderealBits(d.sidereal_bits.bits())),
            )
        };

        Self {
            ephemeris_source: ephemeris_source.unwrap_or_else(|| default_source(&d)),
            ephe_path,
            jpl_filename,
            sidereal_mode,
            sidereal_t0: sid_t0,
            sidereal_ayan_t0: sid_ayan_t0,
            sidereal_bits: sid_bits,
            sidereal_t0_is_ut: sid_t0_is_ut,
            topographic,
            astro_models: astro_models.unwrap_or_else(|| AstroModels::from(d.astro_models)),
            tidal_acceleration,
            delta_t_userdef,
            delta_t_table,
            asteroid_numbers,
            planet_moon_numbers,
        }
    }

    #[getter]
    fn ephe_path<'py>(&self, py: Python<'py>) -> PyResult<Option<Bound<'py, PyAny>>> {
        self.ephe_path
            .as_ref()
            .map(|p| pathbuf_to_pypath(py, p))
            .transpose()
    }

    fn __repr__(&self) -> String {
        let ephe_path = match &self.ephe_path {
            Some(p) => format!("Path('{}')", p.display()),
            None => "None".into(),
        };
        let jpl_filename = match &self.jpl_filename {
            Some(s) => format!("'{s}'"),
            None => "None".into(),
        };
        let sidereal_mode = match &self.sidereal_mode {
            Some(m) => m.to_string(),
            None => "None".into(),
        };
        let topographic = match &self.topographic {
            Some(t) => format!("{t}"),
            None => "None".into(),
        };
        let tidal_acceleration = match self.tidal_acceleration {
            Some(v) => v.to_string(),
            None => "None".into(),
        };
        let delta_t_userdef = match self.delta_t_userdef {
            Some(v) => v.to_string(),
            None => "None".into(),
        };
        let delta_t_table = match &self.delta_t_table {
            Some(t) => t.to_string(),
            None => "None".into(),
        };
        format!(
            "EphemerisConfig(ephemeris_source={}, ephe_path={}, jpl_filename={}, sidereal_mode={}, sidereal_t0={}, sidereal_ayan_t0={}, sidereal_bits={}, sidereal_t0_is_ut={}, topographic={}, astro_models={}, tidal_acceleration={}, delta_t_userdef={}, delta_t_table={}, asteroid_numbers={:?}, planet_moon_numbers={:?})",
            self.ephemeris_source,
            ephe_path,
            jpl_filename,
            sidereal_mode,
            self.sidereal_t0,
            self.sidereal_ayan_t0,
            self.sidereal_bits,
            if self.sidereal_t0_is_ut { "True" } else { "False" },
            topographic,
            self.astro_models,
            tidal_acceleration,
            delta_t_userdef,
            delta_t_table,
            self.asteroid_numbers,
            self.planet_moon_numbers,
        )
    }
}

impl From<swisseph::config::EphemerisConfig> for EphemerisConfig {
    fn from(c: swisseph::config::EphemerisConfig) -> Self {
        Self {
            ephemeris_source: EphemerisSource(c.ephemeris_source),
            ephe_path: c.ephe_path,
            jpl_filename: c.jpl_filename,
            sidereal_mode: c.sidereal_mode.map(SiderealMode),
            sidereal_t0: c.sidereal_t0,
            sidereal_ayan_t0: c.sidereal_ayan_t0,
            sidereal_bits: SiderealBits(c.sidereal_bits.bits()),
            sidereal_t0_is_ut: c.sidereal_t0_is_ut,
            topographic: c.topographic.map(TopoPosition::from),
            astro_models: AstroModels::from(c.astro_models),
            tidal_acceleration: c.tidal_acceleration,
            delta_t_userdef: c.delta_t_userdef,
            delta_t_table: c.delta_t_table.map(DeltaTTable),
            asteroid_numbers: c.asteroid_numbers,
            planet_moon_numbers: c.planet_moon_numbers,
        }
    }
}

impl From<&EphemerisConfig> for swisseph::config::EphemerisConfig {
    fn from(c: &EphemerisConfig) -> Self {
        Self {
            ephemeris_source: c.ephemeris_source.0,
            ephe_path: c.ephe_path.clone(),
            jpl_filename: c.jpl_filename.clone(),
            sidereal_mode: c.sidereal_mode.map(|m| m.0),
            sidereal_t0: c.sidereal_t0,
            sidereal_ayan_t0: c.sidereal_ayan_t0,
            sidereal_bits: swisseph::flags::SiderealBits::from_bits_retain(c.sidereal_bits.0),
            sidereal_t0_is_ut: c.sidereal_t0_is_ut,
            topographic: c.topographic.as_ref().map(Into::into),
            astro_models: (&c.astro_models).into(),
            tidal_acceleration: c.tidal_acceleration,
            delta_t_userdef: c.delta_t_userdef,
            delta_t_table: c.delta_t_table.as_ref().map(|t| t.0.clone()),
            asteroid_numbers: c.asteroid_numbers.clone(),
            planet_moon_numbers: c.planet_moon_numbers.clone(),
            // #[doc(hidden)] upstream, no semver guarantee: never exposed to
            // Python, always the SE3 default.
            se2_semantics: swisseph::config::Se2Semantics::default(),
        }
    }
}

// ---------------------------------------------------------------------------
// Module registration
// ---------------------------------------------------------------------------

pub fn register(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_class::<TopoPosition>()?;
    m.add_class::<DeltaTTable>()?;
    m.add_class::<AstroModels>()?;
    m.add_class::<EphemerisConfig>()?;
    Ok(())
}
