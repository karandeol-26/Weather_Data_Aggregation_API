import numpy as np

CITY_COORDS = {
    "Atlanta": (33.7490, -84.3880),
    "New York": (40.7128, -74.0060),
    "San Francisco": (37.7749, -122.4194),
    "London": (51.5072, -0.1276),
    "Tokyo": (35.6895, 139.6917),
}


def get_city_coordinates(city: str):
    if city not in CITY_COORDS:
        raise ValueError(f"City '{city}' not supported.")
    return CITY_COORDS[city]


def rolling_average(arr: np.ndarray, window: int):
    if len(arr) < window:
        return []
    return np.convolve(arr, np.ones(window) / window, mode="valid").tolist()
