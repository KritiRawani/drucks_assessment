import math

def estimate_time(bbox, layers, speed=60):
    width = bbox["max_x"] - bbox["min_x"]
    depth = bbox["max_y"] - bbox["min_y"]

    # Diagonal-based approximation (better than rectangle)
    diagonal = math.sqrt(width**2 + depth**2)

    # Shape complexity factor (tunable)
    k = 3.0

    perimeter = k * diagonal

    total_path = perimeter * layers

    time_seconds = total_path / speed

    return time_seconds