use pyo3::prelude::*;

mod date;

#[pymodule]
fn _native(m: &Bound<'_, PyModule>) -> PyResult<()> {
    let py = m.py();

    let date_mod = PyModule::new(py, "date")?;
    date::register(&date_mod)?;
    m.add_submodule(&date_mod)?;

    py.import("sys")?
        .getattr("modules")?
        .set_item("swisseph_rs._native.date", &date_mod)?;

    Ok(())
}
