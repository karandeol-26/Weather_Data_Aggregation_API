# Weather Data Aggregation API
A FastAPI microservice that fetches real-time weather data from Open-Meteo
and uses NumPy to compute temperature statistics including mean, min/max,
standard deviation, hourly changes, and rolling averages.

## Features
- City-based weather lookup
- Raw and processed endpoints
- Fast numerical analysis with NumPy
- Clean structured JSON responses with Pydantic

## Endpoints
GET /weather?city=Atlanta
GET /weather/raw?city=Atlanta

## Run Locally
pip install -r requirements.txt
uvicorn main:app --reload

Open the docs:
http://127.0.0.1:8000/docs
