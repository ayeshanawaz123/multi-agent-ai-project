import math
from typing import Tuple

def calculate_cargo_travel_time(origin_coords: Tuple[float, float],
                                destination_coords: Tuple[float, float],
                                cruising_speed_kmh: float = 750.0) -> float:
    
    def to_radians(degrees):
        return degrees * (math.pi / 180)

    lat1, lon1 = map(to_radians, origin_coords)
    lat2, lon2 = map(to_radians, destination_coords)

    EARTH_RADIUS_KM = 6371.0

    dlon = lon2 - lon1
    dlat = lat2 - lat1

    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2) ** 2
    )

    c = 2 * math.asin(math.sqrt(a))
    distance = EARTH_RADIUS_KM * c

    actual_distance = distance * 1.1

    flight_time = (actual_distance / cruising_speed_kmh) + 1.0

    return round(flight_time, 2)
