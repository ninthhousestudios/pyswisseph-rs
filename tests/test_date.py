from swisseph_rs.date import julday

GREGORIAN = 1


def test_julday_j2000():
    """J2000.0 = 2000 Jan 1.5 TT → JD 2451545.0"""
    assert julday(2000, 1, 1, 12.0, GREGORIAN) == 2451545.0
