use pyo3::prelude::*;
use swisseph::date;
use swisseph::types::CalendarType;

#[pyfunction]
#[pyo3(signature = (year, month, day, hour, cal))]
fn julday(year: i32, month: i32, day: i32, hour: f64, cal: i32) -> PyResult<f64> {
    let cal = CalendarType::try_from(cal)
        .map_err(|e| pyo3::exceptions::PyValueError::new_err(e.to_string()))?;
    Ok(date::julday(year, month, day, hour, cal))
}

pub fn register(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(julday, m)?)?;
    Ok(())
}
