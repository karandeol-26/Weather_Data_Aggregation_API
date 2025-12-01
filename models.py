from pydantic import BaseModel
from typing import List


class WeatherResponse(BaseModel):
    city: str
    mean_temperature: float
    min_temperature: float
    max_temperature: float
    std_deviation: float
    hourly_diff: List[float]
    rolling_avg_3h: List[float]
    rolling_avg_6h: List[float]
    rolling_avg_12h: List[float]
