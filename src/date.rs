use pyo3::prelude::*;
use swisseph::date;
use swisseph::types::CalendarType;

use crate::errors;

#[pyfunction]
#[pyo3(signature = (year, month, day, hour, cal))]
fn julday(py: Python<'_>, year: i32, month: i32, day: i32, hour: f64, cal: i32) -> PyResult<f64> {
    let cal = CalendarType::try_from(cal).map_err(|e| errors::to_pyerr(py, e))?;
    Ok(date::julday(year, month, day, hour, cal))
}

pub fn register(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(julday, m)?)?;
    Ok(())
}
