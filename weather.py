import requests
import numpy as np
from utils import get_city_coordinates, rolling_average
from models import WeatherResponse


def fetch_raw_weather(city: str):
    lat, lon = get_city_coordinates(city)

    url = (
        f"https://api.open-meteo.com/v1/forecast?"
        f"latitude={lat}&longitude={lon}&hourly=temperature_2m"
    )

    response = requests.get(url).json()

    if "hourly" not in response:
        raise ValueError("Invalid data received from Open-Meteo")

    return response


def fetch_and_process_weather(city: str) -> WeatherResponse:
    raw = fetch_raw_weather(city)
    temps = np.array(raw["hourly"]["temperature_2m"])

    mean_temp = float(np.mean(temps))
    min_temp = float(np.min(temps))
    max_temp = float(np.max(temps))
    std_dev = float(np.std(temps))

    temp_diff = np.diff(temps).tolist()

    rolling_3 = rolling_average(temps, 3)
    rolling_6 = rolling_average(temps, 6)
    rolling_12 = rolling_average(temps, 12)

    return WeatherResponse(
        city=city,
        mean_temperature=mean_temp,
        min_temperature=min_temp,
        max_temperature=max_temp,
        std_deviation=std_dev,
        hourly_diff=temp_diff,
        rolling_avg_3h=rolling_3,
        rolling_avg_6h=rolling_6,
        rolling_avg_12h=rolling_12,
    )
