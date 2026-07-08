use pyo3::prelude::*;

mod date;
pub(crate) mod errors;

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

    let date_mod = PyModule::new(py, "date")?;
    date::register(&date_mod)?;
    m.add_submodule(&date_mod)?;
    py.import("sys")?
        .getattr("modules")?
        .set_item("swisseph_rs._native.date", &date_mod)?;

    Ok(())
}
