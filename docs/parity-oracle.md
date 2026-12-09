# Parity oracle

> **Stale since pyswisseph-rs 0.3.0 (swisseph-rs 0.4.x, SE3 3.00).** The oracle
> below is C 2.10.0x. Against it, positions still pass, but the speed and
> eclipse cases fail by the documented SE3 changes (latitude speeds up to
> ~6e-6 °/day, eclipse central line ~0.02°, contacts ~11 s). Rebuilding the
> oracle from SE3 C sources is tracked in yojana (see pyswisseph-rs/36
> follow-up). Until then, a parity failure is only meaningful on positions.

The parity suite (`uv run --group parity pytest -m parity`) diffs against C
`pyswisseph`. swisseph-rs >= 0.3.0 ports C **2.10.04**; PyPI `pyswisseph` is
2.10.03 at most (2.10.3.2). Against 2.10.03 the Delta-T-sensitive cases are
strict-xfail (`DELTAT_2_10_04` in `tests/test_parity.py`), and the rest pass.

To check full parity, build a 2.10.04 oracle from the pyswisseph sdist with its
bundled `libswe/` sources swapped for the tagged C release:

```bash
mkdir -p /tmp/pyswe-src /tmp/swe-2.10.04 /tmp/pyswe-wheel
# 1. pyswisseph 2.10.3.2 sdist → /tmp/pyswe-src (from PyPI), untar it.
# 2. Pristine C sources (the local checkout may carry edits / post-tag commits):
git -C ../swisseph archive v2.10.04 | tar x -C /tmp/swe-2.10.04
cd /tmp/pyswe-src/pyswisseph-2.10.3.2/libswe
for f in *.c *.h; do [ -f /tmp/swe-2.10.04/$f ] && cp /tmp/swe-2.10.04/$f $f; done
# 3. 2.10.04 removed SE_FNAME_DFT2; drop the one glue line that exports it.
cd .. && sed -i '/"FNAME_DFT2", SE_FNAME_DFT2/d' pyswisseph.c
uv build --wheel --out-dir /tmp/pyswe-wheel .
# 4. Overlay it on the dev env (does not touch the lockfile):
cd <repo> && uv run --with /tmp/pyswe-wheel/pyswisseph-*.whl pytest -q -m parity
```

`swisseph.version` must print `2.10.04`. Expected result: every parity test
passes, no xfails.
