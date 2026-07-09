// SPDX-License-Identifier: AGPL-3.0-or-later
// Copyright (C) 2026 Ninth House Studios

use pyo3::prelude::*;

use crate::flags::EclipseFlags;

fn ecl_flags_from(f: swisseph::EclipseFlags) -> EclipseFlags {
    EclipseFlags(f.bits())
}

// ---------------------------------------------------------------------------
// EclipseWhere
// ---------------------------------------------------------------------------

#[pyclass(frozen, get_all, module = "swisseph_rs.eclipse")]
#[derive(Clone)]
pub struct EclipseWhere {
    pub central_longitude: f64,
    pub central_latitude: f64,
    pub core_diameter_km: f64,
    pub penumbra_diameter_km: f64,
    pub shadow_axis_distance_km: f64,
    pub umbra_diameter_fundamental_km: f64,
    pub penumbra_diameter_fundamental_km: f64,
    pub cos_umbra_half_angle: f64,
    pub cos_penumbra_half_angle: f64,
    pub flags: EclipseFlags,
}

#[pymethods]
impl EclipseWhere {
    fn __repr__(&self) -> String {
        format!(
            "EclipseWhere(lon={:.4}, lat={:.4}, flags={})",
            self.central_longitude, self.central_latitude, self.flags,
        )
    }
}

impl From<swisseph::eclipse::EclipseWhere> for EclipseWhere {
    fn from(r: swisseph::eclipse::EclipseWhere) -> Self {
        Self {
            central_longitude: r.central_longitude,
            central_latitude: r.central_latitude,
            core_diameter_km: r.core_diameter_km,
            penumbra_diameter_km: r.penumbra_diameter_km,
            shadow_axis_distance_km: r.shadow_axis_distance_km,
            umbra_diameter_fundamental_km: r.umbra_diameter_fundamental_km,
            penumbra_diameter_fundamental_km: r.penumbra_diameter_fundamental_km,
            cos_umbra_half_angle: r.cos_umbra_half_angle,
            cos_penumbra_half_angle: r.cos_penumbra_half_angle,
            flags: ecl_flags_from(r.flags),
        }
    }
}

// ---------------------------------------------------------------------------
// EclipseHow
// ---------------------------------------------------------------------------

#[pyclass(frozen, get_all, module = "swisseph_rs.eclipse")]
#[derive(Clone)]
pub struct EclipseHow {
    pub magnitude: f64,
    pub diameter_ratio: f64,
    pub obscuration: f64,
    pub core_diameter_km: f64,
    pub azimuth: f64,
    pub true_altitude: f64,
    pub apparent_altitude: f64,
    pub elongation: f64,
    pub nasa_magnitude: f64,
    pub saros_series: f64,
    pub saros_member: f64,
    pub flags: EclipseFlags,
}

#[pymethods]
impl EclipseHow {
    fn __repr__(&self) -> String {
        format!(
            "EclipseHow(magnitude={:.6}, obscuration={:.6}, flags={})",
            self.magnitude, self.obscuration, self.flags,
        )
    }
}

impl From<swisseph::eclipse::EclipseHow> for EclipseHow {
    fn from(r: swisseph::eclipse::EclipseHow) -> Self {
        Self {
            magnitude: r.magnitude,
            diameter_ratio: r.diameter_ratio,
            obscuration: r.obscuration,
            core_diameter_km: r.core_diameter_km,
            azimuth: r.azimuth,
            true_altitude: r.true_altitude,
            apparent_altitude: r.apparent_altitude,
            elongation: r.elongation,
            nasa_magnitude: r.nasa_magnitude,
            saros_series: r.saros_series,
            saros_member: r.saros_member,
            flags: ecl_flags_from(r.flags),
        }
    }
}

// ---------------------------------------------------------------------------
// SolarEclipseGlobal
// ---------------------------------------------------------------------------

#[pyclass(frozen, get_all, module = "swisseph_rs.eclipse")]
#[derive(Clone)]
pub struct SolarEclipseGlobal {
    pub time_maximum: f64,
    pub time_ra_conjunction: f64,
    pub time_begin: f64,
    pub time_end: f64,
    pub time_totality_begin: f64,
    pub time_totality_end: f64,
    pub time_centerline_begin: f64,
    pub time_centerline_end: f64,
    pub flags: EclipseFlags,
}

#[pymethods]
impl SolarEclipseGlobal {
    fn __repr__(&self) -> String {
        format!(
            "SolarEclipseGlobal(time_maximum={:.6}, flags={})",
            self.time_maximum, self.flags,
        )
    }
}

impl From<swisseph::eclipse::SolarEclipseGlobal> for SolarEclipseGlobal {
    fn from(r: swisseph::eclipse::SolarEclipseGlobal) -> Self {
        Self {
            time_maximum: r.time_maximum,
            time_ra_conjunction: r.time_ra_conjunction,
            time_begin: r.time_begin,
            time_end: r.time_end,
            time_totality_begin: r.time_totality_begin,
            time_totality_end: r.time_totality_end,
            time_centerline_begin: r.time_centerline_begin,
            time_centerline_end: r.time_centerline_end,
            flags: ecl_flags_from(r.flags),
        }
    }
}

// ---------------------------------------------------------------------------
// SolarEclipseLocal
// ---------------------------------------------------------------------------

#[pyclass(frozen, get_all, module = "swisseph_rs.eclipse")]
#[derive(Clone)]
pub struct SolarEclipseLocal {
    pub time_maximum: f64,
    pub time_first_contact: f64,
    pub time_second_contact: f64,
    pub time_third_contact: f64,
    pub time_fourth_contact: f64,
    pub time_sunrise: f64,
    pub time_sunset: f64,
    pub attr: EclipseHow,
    pub flags: EclipseFlags,
}

#[pymethods]
impl SolarEclipseLocal {
    fn __repr__(&self) -> String {
        format!(
            "SolarEclipseLocal(time_maximum={:.6}, flags={})",
            self.time_maximum, self.flags,
        )
    }
}

impl From<swisseph::eclipse::SolarEclipseLocal> for SolarEclipseLocal {
    fn from(r: swisseph::eclipse::SolarEclipseLocal) -> Self {
        Self {
            time_maximum: r.time_maximum,
            time_first_contact: r.time_first_contact,
            time_second_contact: r.time_second_contact,
            time_third_contact: r.time_third_contact,
            time_fourth_contact: r.time_fourth_contact,
            time_sunrise: r.time_sunrise,
            time_sunset: r.time_sunset,
            attr: EclipseHow::from(r.attr),
            flags: ecl_flags_from(r.flags),
        }
    }
}

// ---------------------------------------------------------------------------
// LunarEclipseHow
// ---------------------------------------------------------------------------

#[pyclass(frozen, get_all, module = "swisseph_rs.eclipse")]
#[derive(Clone)]
pub struct LunarEclipseHow {
    pub umbral_magnitude: f64,
    pub penumbral_magnitude: f64,
    pub azimuth: f64,
    pub true_altitude: f64,
    pub apparent_altitude: f64,
    pub distance_from_opposition: f64,
    pub saros_series: f64,
    pub saros_member: f64,
    pub flags: EclipseFlags,
}

#[pymethods]
impl LunarEclipseHow {
    fn __repr__(&self) -> String {
        format!(
            "LunarEclipseHow(umbral_magnitude={:.6}, penumbral_magnitude={:.6}, flags={})",
            self.umbral_magnitude, self.penumbral_magnitude, self.flags,
        )
    }
}

impl From<swisseph::eclipse::LunarEclipseHow> for LunarEclipseHow {
    fn from(r: swisseph::eclipse::LunarEclipseHow) -> Self {
        Self {
            umbral_magnitude: r.umbral_magnitude,
            penumbral_magnitude: r.penumbral_magnitude,
            azimuth: r.azimuth,
            true_altitude: r.true_altitude,
            apparent_altitude: r.apparent_altitude,
            distance_from_opposition: r.distance_from_opposition,
            saros_series: r.saros_series,
            saros_member: r.saros_member,
            flags: ecl_flags_from(r.flags),
        }
    }
}

// ---------------------------------------------------------------------------
// LunarEclipseGlobal
// ---------------------------------------------------------------------------

#[pyclass(frozen, get_all, module = "swisseph_rs.eclipse")]
#[derive(Clone)]
pub struct LunarEclipseGlobal {
    pub time_maximum: f64,
    pub time_partial_begin: f64,
    pub time_partial_end: f64,
    pub time_totality_begin: f64,
    pub time_totality_end: f64,
    pub time_penumbral_begin: f64,
    pub time_penumbral_end: f64,
    pub flags: EclipseFlags,
}

#[pymethods]
impl LunarEclipseGlobal {
    fn __repr__(&self) -> String {
        format!(
            "LunarEclipseGlobal(time_maximum={:.6}, flags={})",
            self.time_maximum, self.flags,
        )
    }
}

impl From<swisseph::eclipse::LunarEclipseGlobal> for LunarEclipseGlobal {
    fn from(r: swisseph::eclipse::LunarEclipseGlobal) -> Self {
        Self {
            time_maximum: r.time_maximum,
            time_partial_begin: r.time_partial_begin,
            time_partial_end: r.time_partial_end,
            time_totality_begin: r.time_totality_begin,
            time_totality_end: r.time_totality_end,
            time_penumbral_begin: r.time_penumbral_begin,
            time_penumbral_end: r.time_penumbral_end,
            flags: ecl_flags_from(r.flags),
        }
    }
}

// ---------------------------------------------------------------------------
// LunarEclipseLocal
// ---------------------------------------------------------------------------

#[pyclass(frozen, get_all, module = "swisseph_rs.eclipse")]
#[derive(Clone)]
pub struct LunarEclipseLocal {
    pub time_maximum: f64,
    pub time_partial_begin: f64,
    pub time_partial_end: f64,
    pub time_totality_begin: f64,
    pub time_totality_end: f64,
    pub time_penumbral_begin: f64,
    pub time_penumbral_end: f64,
    pub time_moonrise: f64,
    pub time_moonset: f64,
    pub attr: LunarEclipseHow,
    pub flags: EclipseFlags,
}

#[pymethods]
impl LunarEclipseLocal {
    fn __repr__(&self) -> String {
        format!(
            "LunarEclipseLocal(time_maximum={:.6}, flags={})",
            self.time_maximum, self.flags,
        )
    }
}

impl From<swisseph::eclipse::LunarEclipseLocal> for LunarEclipseLocal {
    fn from(r: swisseph::eclipse::LunarEclipseLocal) -> Self {
        Self {
            time_maximum: r.time_maximum,
            time_partial_begin: r.time_partial_begin,
            time_partial_end: r.time_partial_end,
            time_totality_begin: r.time_totality_begin,
            time_totality_end: r.time_totality_end,
            time_penumbral_begin: r.time_penumbral_begin,
            time_penumbral_end: r.time_penumbral_end,
            time_moonrise: r.time_moonrise,
            time_moonset: r.time_moonset,
            attr: LunarEclipseHow::from(r.attr),
            flags: ecl_flags_from(r.flags),
        }
    }
}

// ---------------------------------------------------------------------------
// OccultGlobal
// ---------------------------------------------------------------------------

#[pyclass(frozen, get_all, module = "swisseph_rs.eclipse")]
#[derive(Clone)]
pub struct OccultGlobal {
    pub time_maximum: f64,
    pub time_ra_conjunction: f64,
    pub time_begin: f64,
    pub time_end: f64,
    pub time_totality_begin: f64,
    pub time_totality_end: f64,
    pub time_centerline_begin: f64,
    pub time_centerline_end: f64,
    pub flags: EclipseFlags,
}

#[pymethods]
impl OccultGlobal {
    fn __repr__(&self) -> String {
        format!(
            "OccultGlobal(time_maximum={:.6}, flags={})",
            self.time_maximum, self.flags,
        )
    }
}

impl From<swisseph::eclipse::OccultGlobal> for OccultGlobal {
    fn from(r: swisseph::eclipse::OccultGlobal) -> Self {
        Self {
            time_maximum: r.time_maximum,
            time_ra_conjunction: r.time_ra_conjunction,
            time_begin: r.time_begin,
            time_end: r.time_end,
            time_totality_begin: r.time_totality_begin,
            time_totality_end: r.time_totality_end,
            time_centerline_begin: r.time_centerline_begin,
            time_centerline_end: r.time_centerline_end,
            flags: ecl_flags_from(r.flags),
        }
    }
}

// ---------------------------------------------------------------------------
// OccultLocal
// ---------------------------------------------------------------------------

#[pyclass(frozen, get_all, module = "swisseph_rs.eclipse")]
#[derive(Clone)]
pub struct OccultLocal {
    pub time_maximum: f64,
    pub time_first_contact: f64,
    pub time_second_contact: f64,
    pub time_third_contact: f64,
    pub time_fourth_contact: f64,
    pub time_rise: f64,
    pub time_set: f64,
    pub attr: EclipseHow,
    pub flags: EclipseFlags,
}

#[pymethods]
impl OccultLocal {
    fn __repr__(&self) -> String {
        format!(
            "OccultLocal(time_maximum={:.6}, flags={})",
            self.time_maximum, self.flags,
        )
    }
}

impl From<swisseph::eclipse::OccultLocal> for OccultLocal {
    fn from(r: swisseph::eclipse::OccultLocal) -> Self {
        Self {
            time_maximum: r.time_maximum,
            time_first_contact: r.time_first_contact,
            time_second_contact: r.time_second_contact,
            time_third_contact: r.time_third_contact,
            time_fourth_contact: r.time_fourth_contact,
            time_rise: r.time_rise,
            time_set: r.time_set,
            attr: EclipseHow::from(r.attr),
            flags: ecl_flags_from(r.flags),
        }
    }
}

// ---------------------------------------------------------------------------
// Module registration
// ---------------------------------------------------------------------------

pub fn register(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_class::<EclipseWhere>()?;
    m.add_class::<EclipseHow>()?;
    m.add_class::<SolarEclipseGlobal>()?;
    m.add_class::<SolarEclipseLocal>()?;
    m.add_class::<LunarEclipseHow>()?;
    m.add_class::<LunarEclipseGlobal>()?;
    m.add_class::<LunarEclipseLocal>()?;
    m.add_class::<OccultGlobal>()?;
    m.add_class::<OccultLocal>()?;
    Ok(())
}
