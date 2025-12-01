from fastapi import FastAPI, HTTPException
from weather import fetch_and_process_weather, fetch_raw_weather
from models import WeatherResponse
from typing import Optional

app = FastAPI(title="Weather Data Aggregation API")


@app.get("/weather", response_model=WeatherResponse)
def get_weather(city: str):
    try:
        return fetch_and_process_weather(city)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/weather/raw")
def get_raw_weather(city: str):
    try:
        return fetch_raw_weather(city)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
