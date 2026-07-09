# SPDX-License-Identifier: AGPL-3.0-or-later
from typing import Never, Self, final

__all__ = ["Star", "StarCatalog", "builtin_star", "load_catalog"]

@final
class Star:
    name: str
    bayer: str
    skey: str
    epoch: float
    ra: float
    de: float
    ramot: float
    demot: float
    radvel: float
    parall: float
    mag: float
    def __new__(cls, _: Never, /) -> Self: ...

@final
class StarCatalog:
    def __new__(cls, _: Never, /) -> Self: ...
    @property
    def bayer_records(self) -> list[Star]: ...
    @property
    def named_records(self) -> list[Star]: ...
    def n_real(self) -> int: ...
    def n_named(self) -> int: ...
    def search(self, input: str) -> Star:
        """Look up a star by sequential number, Bayer designation, or traditional name."""
        ...

def builtin_star(input: str) -> Star | None:
    """Hardcoded fallback record for the 8 ayanamsa reference stars."""
    ...

def load_catalog(ephe_path: str | None = None) -> StarCatalog:
    """Load the fixed-star catalog from ``sefstars.txt``."""
    ...
