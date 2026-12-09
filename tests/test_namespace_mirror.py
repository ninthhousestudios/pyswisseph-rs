"""Verify __init__.py mirrors lib.rs m.add_class registrations exactly."""

import re
from pathlib import Path


def test_namespace_mirrors_crate_root() -> None:
    """Top-level type set must match lib.rs add_class + SwissephError."""
    lib_rs = Path("src/lib.rs").read_text()
    init_py = Path("python/swisseph_rs/__init__.py").read_text()
    init_pyi = Path("python/swisseph_rs/__init__.pyi").read_text()

    crate_types = set(re.findall(r"m\.add_class::<\w+::(\w+)>\(\)", lib_rs))
    crate_types.add("SwissephError")

    def extract_types_from_all(text: str) -> set[str]:
        m = re.search(r"__all__\s*=\s*\[(.*?)\]", text, re.DOTALL)
        assert m, "__all__ not found"
        # Types only: ALL_CAPS build constants (EMBEDDED_EPHE) are not types.
        return {
            n
            for n in re.findall(r'"(\w+)"', m.group(1))
            if n[0].isupper() and not n.isupper()
        }

    py_types = extract_types_from_all(init_py)
    pyi_types = extract_types_from_all(init_pyi)

    assert crate_types == py_types, (
        f"__init__.py drift — "
        f"missing: {crate_types - py_types}, extra: {py_types - crate_types}"
    )
    assert crate_types == pyi_types, (
        f"__init__.pyi drift — "
        f"missing: {crate_types - pyi_types}, extra: {pyi_types - crate_types}"
    )
