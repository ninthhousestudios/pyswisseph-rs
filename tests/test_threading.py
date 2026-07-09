"""Threading proof: bit-identical parallel results + GIL-release speedup.

One shared Ephemeris, no mutex, no per-thread instances.
"""

import concurrent.futures
import os
import time

import pytest

from swisseph_rs import (
    Body,
    CalcFlags,
    EclipseFlags,
    Ephemeris,
    EphemerisConfig,
    HouseSystem,
)

J2000 = 2451545.0
BODIES = [
    Body.SUN,
    Body.MOON,
    Body.MERCURY,
    Body.VENUS,
    Body.MARS,
    Body.JUPITER,
    Body.SATURN,
]
FLAGS = CalcFlags.SPEED


@pytest.fixture(scope="module")
def eph():
    return Ephemeris(EphemerisConfig())


# ---------------------------------------------------------------------------
# Workload building blocks
# ---------------------------------------------------------------------------


def _calc_batch(eph, jd_start, n_jds):
    results = []
    for i in range(n_jds):
        jd = jd_start + i
        for body in BODIES:
            r = eph.calc(jd, body, FLAGS)
            results.append(r.data)
    return results


def _houses_batch(eph, jd_start, n_jds):
    locations = [(51.5, 0.0), (40.7, -74.0), (35.7, 139.7), (-33.9, 151.2)]
    results = []
    for i in range(n_jds):
        jd = jd_start + i
        for lat, lon in locations:
            r = eph.houses(jd, lat, lon, HouseSystem.PLACIDUS)
            results.append((r.cusps, r.ascmc.ascendant, r.ascmc.mc))
    return results


def _eclipse_search(eph, jd_start):
    r = eph.sol_eclipse_when_glob(jd_start, CalcFlags(0), EclipseFlags(0), False)
    return (r.time_maximum, r.time_begin, r.time_end, int(r.flags))


def _mixed_workload(eph, slot, n_jds=10):
    jd_base = J2000 + slot * n_jds
    return (
        _calc_batch(eph, jd_base, n_jds),
        _houses_batch(eph, jd_base, n_jds),
        _eclipse_search(eph, jd_base),
    )


# ---------------------------------------------------------------------------
# Bit-identical: N-thread results == serial results
# ---------------------------------------------------------------------------

N_THREADS = 4
N_JDS_PER_SLOT = 10


class TestBitIdentical:
    def test_parallel_results_match_serial(self, eph):
        """N threads sharing one Ephemeris produce bit-identical results to serial."""
        serial = [_mixed_workload(eph, s, N_JDS_PER_SLOT) for s in range(N_THREADS)]

        with concurrent.futures.ThreadPoolExecutor(max_workers=N_THREADS) as pool:
            futures = [
                pool.submit(_mixed_workload, eph, s, N_JDS_PER_SLOT)
                for s in range(N_THREADS)
            ]
            parallel = [f.result() for f in futures]

        for s in range(N_THREADS):
            s_calc, s_houses, s_eclipse = serial[s]
            p_calc, p_houses, p_eclipse = parallel[s]
            assert s_calc == p_calc, f"calc mismatch at slot {s}"
            assert s_houses == p_houses, f"houses mismatch at slot {s}"
            assert s_eclipse == p_eclipse, f"eclipse search mismatch at slot {s}"

    def test_overlapping_jds_bit_identical(self, eph):
        """Multiple threads computing the SAME JD range produce identical results."""
        serial = _calc_batch(eph, J2000, 20)

        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
            futures = [pool.submit(_calc_batch, eph, J2000, 20) for _ in range(4)]
            for f in futures:
                assert f.result() == serial


# ---------------------------------------------------------------------------
# GIL-release speedup smoke test
# ---------------------------------------------------------------------------

SPEEDUP_JDS_PER_WORKER = 500


def _calc_only_batch(eph, jd_start, n_jds):
    for i in range(n_jds):
        jd = jd_start + i
        for body in BODIES:
            eph.calc(jd, body, FLAGS)


class TestGILReleaseSpeedup:
    @pytest.mark.gil_speedup
    def test_multithreaded_faster_than_serial(self, eph):
        """Wall time with N threads < serial, proving GIL is released."""
        n_workers = min(4, os.cpu_count() or 2)
        if n_workers < 2:
            pytest.skip("Need 2+ CPUs for speedup test")

        # Serial: one thread does all the work
        t0 = time.perf_counter()
        for slot in range(n_workers):
            _calc_only_batch(
                eph, J2000 + slot * SPEEDUP_JDS_PER_WORKER, SPEEDUP_JDS_PER_WORKER
            )
        serial_time = time.perf_counter() - t0

        # Parallel: n_workers threads split the work
        t0 = time.perf_counter()
        with concurrent.futures.ThreadPoolExecutor(max_workers=n_workers) as pool:
            futures = [
                pool.submit(
                    _calc_only_batch,
                    eph,
                    J2000 + slot * SPEEDUP_JDS_PER_WORKER,
                    SPEEDUP_JDS_PER_WORKER,
                )
                for slot in range(n_workers)
            ]
            for f in futures:
                f.result()
        parallel_time = time.perf_counter() - t0

        speedup = serial_time / parallel_time
        assert speedup > 1.3, (
            f"Expected >1.3x speedup from GIL release, got {speedup:.2f}x "
            f"(serial={serial_time:.3f}s, parallel={parallel_time:.3f}s, "
            f"workers={n_workers})"
        )
