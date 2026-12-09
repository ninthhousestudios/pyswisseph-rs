// SPDX-License-Identifier: AGPL-3.0-or-later
// Copyright (C) 2026 Ninth House Studios

use pyo3::prelude::*;

#[macro_use]
mod types;

mod ayanamsa;
mod azalt;
mod config;
mod crossings;
mod date;
mod eclipse;
mod ephemeris;
pub(crate) mod errors;
mod flags;
mod format;
mod heliacal;
mod houses;
mod math;
mod phenomena;
mod sidereal_time;
mod stars;

#[pymodule]
fn _native(m: &Bound<'_, PyModule>) -> PyResult<()> {
    let py = m.py();

    let errors_mod = PyModule::new(py, "errors")?;
    errors::register(&errors_mod)?;
    m.add_submodule(&errors_mod)?;
    py.import("sys")?
        .getattr("modules")?
        .set_item("swisseph_rs._native.errors", &errors_mod)?;

    m.add("SwissephError", py.get_type::<errors::SwissephError>())?;
    // Build configuration, not a crate symbol (CONTEXT.md deviation 7): whether
    // the SE3 built-in ephemeris (1200-2400 CE) is compiled into this wheel.
    m.add("EMBEDDED_EPHE", cfg!(feature = "embedded-ephe"))?;

    let flags_mod = PyModule::new(py, "flags")?;
    flags::register(&flags_mod)?;
    m.add_submodule(&flags_mod)?;
    py.import("sys")?
        .getattr("modules")?
        .set_item("swisseph_rs._native.flags", &flags_mod)?;

    m.add_class::<flags::CalcFlags>()?;
    m.add_class::<flags::NodApsMethod>()?;
    m.add_class::<flags::EclipseFlags>()?;
    m.add_class::<flags::HeliacalFlags>()?;
    m.add_class::<flags::RiseSetFlags>()?;
    m.add_class::<flags::SiderealBits>()?;
    m.add_class::<flags::SplitDegFlags>()?;
    m.add_class::<flags::VisLimFlags>()?;

    let types_mod = PyModule::new(py, "types")?;
    types::register(&types_mod)?;
    m.add_submodule(&types_mod)?;
    py.import("sys")?
        .getattr("modules")?
        .set_item("swisseph_rs._native.types", &types_mod)?;

    m.add_class::<types::Body>()?;
    m.add_class::<types::CalendarType>()?;
    m.add_class::<types::HouseSystem>()?;
    m.add_class::<types::SiderealMode>()?;
    m.add_class::<types::EphemerisSource>()?;
    m.add_class::<types::FictitiousBody>()?;
    m.add_class::<types::RefracDir>()?;
    m.add_class::<types::AzAltDir>()?;
    m.add_class::<types::HorDir>()?;
    m.add_class::<types::BiasModel>()?;
    m.add_class::<types::DegreeParts>()?;
    m.add_class::<types::DeltaTModel>()?;
    m.add_class::<types::Epsilon>()?;
    m.add_class::<types::FileData>()?;
    m.add_class::<types::FileDataKind>()?;
    m.add_class::<types::FrameTransform>()?;
    m.add_class::<types::JplHorMode>()?;
    m.add_class::<types::JplHoraMode>()?;
    m.add_class::<types::Nutation>()?;
    m.add_class::<types::NutationModel>()?;
    m.add_class::<types::PrecessionDirection>()?;
    m.add_class::<types::PrecessionModel>()?;
    m.add_class::<types::SiderealTimeModel>()?;
    m.add_class::<types::UtcComponents>()?;
    m.add_class::<types::UtcToJd>()?;

    let config_mod = PyModule::new(py, "config")?;
    config::register(&config_mod)?;
    m.add_submodule(&config_mod)?;
    py.import("sys")?
        .getattr("modules")?
        .set_item("swisseph_rs._native.config", &config_mod)?;

    m.add_class::<config::EphemerisConfig>()?;
    m.add_class::<config::TopoPosition>()?;
    m.add_class::<config::AstroModels>()?;

    let date_mod = PyModule::new(py, "date")?;
    date::register(&date_mod)?;
    m.add_submodule(&date_mod)?;
    py.import("sys")?
        .getattr("modules")?
        .set_item("swisseph_rs._native.date", &date_mod)?;

    let ephemeris_mod = PyModule::new(py, "ephemeris")?;
    ephemeris::register(&ephemeris_mod)?;
    m.add_submodule(&ephemeris_mod)?;
    py.import("sys")?
        .getattr("modules")?
        .set_item("swisseph_rs._native.ephemeris", &ephemeris_mod)?;

    m.add_class::<ephemeris::Ephemeris>()?;
    m.add_class::<ephemeris::CalcResult>()?;
    m.add_class::<ephemeris::RiseSetResult>()?;

    let phenomena_mod = PyModule::new(py, "phenomena")?;
    phenomena::register(&phenomena_mod)?;
    m.add_submodule(&phenomena_mod)?;
    py.import("sys")?
        .getattr("modules")?
        .set_item("swisseph_rs._native.phenomena", &phenomena_mod)?;

    m.add_class::<phenomena::Phenomena>()?;
    m.add_class::<phenomena::NodesApsides>()?;
    m.add_class::<phenomena::OrbitalElements>()?;

    let eclipse_mod = PyModule::new(py, "eclipse")?;
    eclipse::register(&eclipse_mod)?;
    m.add_submodule(&eclipse_mod)?;
    py.import("sys")?
        .getattr("modules")?
        .set_item("swisseph_rs._native.eclipse", &eclipse_mod)?;

    m.add_class::<eclipse::EclipseWhere>()?;
    m.add_class::<eclipse::EclipseHow>()?;
    m.add_class::<eclipse::SolarEclipseGlobal>()?;
    m.add_class::<eclipse::SolarEclipseLocal>()?;
    m.add_class::<eclipse::LunarEclipseHow>()?;
    m.add_class::<eclipse::LunarEclipseGlobal>()?;
    m.add_class::<eclipse::LunarEclipseLocal>()?;
    m.add_class::<eclipse::OccultGlobal>()?;
    m.add_class::<eclipse::OccultLocal>()?;

    let crossings_mod = PyModule::new(py, "crossings")?;
    crossings::register(&crossings_mod)?;
    m.add_submodule(&crossings_mod)?;
    py.import("sys")?
        .getattr("modules")?
        .set_item("swisseph_rs._native.crossings", &crossings_mod)?;

    m.add_class::<crossings::MoonCrossing>()?;

    let stars_mod = PyModule::new(py, "stars")?;
    stars::register(&stars_mod)?;
    m.add_submodule(&stars_mod)?;
    py.import("sys")?
        .getattr("modules")?
        .set_item("swisseph_rs._native.stars", &stars_mod)?;

    m.add_class::<stars::Star>()?;
    m.add_class::<stars::StarCatalog>()?;

    let heliacal_mod = PyModule::new(py, "heliacal")?;
    heliacal::register(&heliacal_mod)?;
    m.add_submodule(&heliacal_mod)?;
    py.import("sys")?
        .getattr("modules")?
        .set_item("swisseph_rs._native.heliacal", &heliacal_mod)?;

    m.add_class::<heliacal::HeliacalEventType>()?;
    m.add_class::<heliacal::VisLimitResult>()?;
    m.add_class::<heliacal::HeliacalAngleResult>()?;
    m.add_class::<heliacal::HeliacalPheno>()?;
    m.add_class::<heliacal::HeliacalEvent>()?;

    let houses_mod = PyModule::new(py, "houses")?;
    houses::register(&houses_mod)?;
    m.add_submodule(&houses_mod)?;
    py.import("sys")?
        .getattr("modules")?
        .set_item("swisseph_rs._native.houses", &houses_mod)?;

    m.add_class::<houses::AscMc>()?;
    m.add_class::<houses::HouseResult>()?;

    let sidereal_time_mod = PyModule::new(py, "sidereal_time")?;
    sidereal_time::register(&sidereal_time_mod)?;
    m.add_submodule(&sidereal_time_mod)?;
    py.import("sys")?
        .getattr("modules")?
        .set_item("swisseph_rs._native.sidereal_time", &sidereal_time_mod)?;

    let math_mod = PyModule::new(py, "math")?;
    math::register(&math_mod)?;
    m.add_submodule(&math_mod)?;
    py.import("sys")?
        .getattr("modules")?
        .set_item("swisseph_rs._native.math", &math_mod)?;

    let format_mod = PyModule::new(py, "format")?;
    format::register(&format_mod)?;
    m.add_submodule(&format_mod)?;
    py.import("sys")?
        .getattr("modules")?
        .set_item("swisseph_rs._native.format", &format_mod)?;

    let azalt_mod = PyModule::new(py, "azalt")?;
    azalt::register(&azalt_mod)?;
    m.add_submodule(&azalt_mod)?;
    py.import("sys")?
        .getattr("modules")?
        .set_item("swisseph_rs._native.azalt", &azalt_mod)?;

    let ayanamsa_mod = PyModule::new(py, "ayanamsa")?;
    ayanamsa::register(&ayanamsa_mod)?;
    m.add_submodule(&ayanamsa_mod)?;
    py.import("sys")?
        .getattr("modules")?
        .set_item("swisseph_rs._native.ayanamsa", &ayanamsa_mod)?;

    Ok(())
}
