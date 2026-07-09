use pyo3::prelude::*;

use crate::flags::CalcFlags;

// ---------------------------------------------------------------------------
// Phenomena
// ---------------------------------------------------------------------------

#[pyclass(frozen, get_all, module = "swisseph_rs.phenomena")]
#[derive(Clone)]
pub struct Phenomena {
    pub phase_angle: f64,
    pub phase: f64,
    pub elongation: f64,
    pub apparent_diameter: f64,
    pub apparent_magnitude: f64,
    pub horizontal_parallax: f64,
    pub flags_used: CalcFlags,
}

#[pymethods]
impl Phenomena {
    fn __repr__(&self) -> String {
        format!(
            "Phenomena(phase_angle={:.4}, elongation={:.4}, mag={:.2}, flags={})",
            self.phase_angle, self.elongation, self.apparent_magnitude, self.flags_used,
        )
    }
}

impl From<(swisseph::Phenomena, swisseph::CalcFlags)> for Phenomena {
    fn from((p, f): (swisseph::Phenomena, swisseph::CalcFlags)) -> Self {
        Self {
            phase_angle: p.phase_angle,
            phase: p.phase,
            elongation: p.elongation,
            apparent_diameter: p.apparent_diameter,
            apparent_magnitude: p.apparent_magnitude,
            horizontal_parallax: p.horizontal_parallax,
            flags_used: CalcFlags(f.bits()),
        }
    }
}

// ---------------------------------------------------------------------------
// NodesApsides
// ---------------------------------------------------------------------------

#[pyclass(frozen, get_all, module = "swisseph_rs.phenomena")]
#[derive(Clone)]
pub struct NodesApsides {
    pub ascending: (f64, f64, f64, f64, f64, f64),
    pub descending: (f64, f64, f64, f64, f64, f64),
    pub perihelion: (f64, f64, f64, f64, f64, f64),
    pub aphelion: (f64, f64, f64, f64, f64, f64),
}

fn arr6_to_tuple(a: [f64; 6]) -> (f64, f64, f64, f64, f64, f64) {
    (a[0], a[1], a[2], a[3], a[4], a[5])
}

#[pymethods]
impl NodesApsides {
    fn __repr__(&self) -> String {
        format!(
            "NodesApsides(asc_lon={:.4}, desc_lon={:.4}, peri_lon={:.4}, aph_lon={:.4})",
            self.ascending.0, self.descending.0, self.perihelion.0, self.aphelion.0,
        )
    }
}

impl From<swisseph::NodesApsides> for NodesApsides {
    fn from(n: swisseph::NodesApsides) -> Self {
        Self {
            ascending: arr6_to_tuple(n.ascending),
            descending: arr6_to_tuple(n.descending),
            perihelion: arr6_to_tuple(n.perihelion),
            aphelion: arr6_to_tuple(n.aphelion),
        }
    }
}

// ---------------------------------------------------------------------------
// OrbitalElements
// ---------------------------------------------------------------------------

#[pyclass(frozen, get_all, module = "swisseph_rs.phenomena")]
#[derive(Clone)]
pub struct OrbitalElements {
    pub semi_major_axis: f64,
    pub eccentricity: f64,
    pub inclination: f64,
    pub ascending_node: f64,
    pub arg_perihelion: f64,
    pub perihelion_lon: f64,
    pub mean_anomaly: f64,
    pub true_anomaly: f64,
    pub eccentric_anomaly: f64,
    pub mean_longitude: f64,
    pub sidereal_period: f64,
    pub mean_daily_motion: f64,
    pub tropical_period: f64,
    pub synodic_period: f64,
    pub perihelion_passage: f64,
    pub perihelion_distance: f64,
    pub aphelion_distance: f64,
}

#[pymethods]
impl OrbitalElements {
    fn __repr__(&self) -> String {
        format!(
            "OrbitalElements(a={:.6}, e={:.6}, i={:.4}, period={:.4}y)",
            self.semi_major_axis, self.eccentricity, self.inclination, self.sidereal_period,
        )
    }
}

impl From<swisseph::OrbitalElements> for OrbitalElements {
    fn from(o: swisseph::OrbitalElements) -> Self {
        Self {
            semi_major_axis: o.semi_major_axis,
            eccentricity: o.eccentricity,
            inclination: o.inclination,
            ascending_node: o.ascending_node,
            arg_perihelion: o.arg_perihelion,
            perihelion_lon: o.perihelion_lon,
            mean_anomaly: o.mean_anomaly,
            true_anomaly: o.true_anomaly,
            eccentric_anomaly: o.eccentric_anomaly,
            mean_longitude: o.mean_longitude,
            sidereal_period: o.sidereal_period,
            mean_daily_motion: o.mean_daily_motion,
            tropical_period: o.tropical_period,
            synodic_period: o.synodic_period,
            perihelion_passage: o.perihelion_passage,
            perihelion_distance: o.perihelion_distance,
            aphelion_distance: o.aphelion_distance,
        }
    }
}

// ---------------------------------------------------------------------------
// Module registration
// ---------------------------------------------------------------------------

pub fn register(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_class::<Phenomena>()?;
    m.add_class::<NodesApsides>()?;
    m.add_class::<OrbitalElements>()?;
    Ok(())
}
