from swisseph_rs.flags import CalcFlags

class Phenomena:
    phase_angle: float
    phase: float
    elongation: float
    apparent_diameter: float
    apparent_magnitude: float
    horizontal_parallax: float
    flags_used: CalcFlags

class NodesApsides:
    ascending: tuple[float, float, float, float, float, float]
    descending: tuple[float, float, float, float, float, float]
    perihelion: tuple[float, float, float, float, float, float]
    aphelion: tuple[float, float, float, float, float, float]

class OrbitalElements:
    semi_major_axis: float
    eccentricity: float
    inclination: float
    ascending_node: float
    arg_perihelion: float
    perihelion_lon: float
    mean_anomaly: float
    true_anomaly: float
    eccentric_anomaly: float
    mean_longitude: float
    sidereal_period: float
    mean_daily_motion: float
    tropical_period: float
    synodic_period: float
    perihelion_passage: float
    perihelion_distance: float
    aphelion_distance: float
