from pydantic import BaseModel, Field
from typing import Optional

class WeatherCoordinates(BaseModel):
    lat: float
    lon: float

class WeatherData(BaseModel):
    temperature_c: float
    condition_text: str
    humidity: int
    wind_kph: float
    feels_like_c: float
    is_day: bool
    uv_index: float = 0.0
    precip_mm: float = 0.0

class StandardWeatherResponse(BaseModel):
    source: str
    location_name: str
    coordinates: WeatherCoordinates
    current: WeatherData
    
class WeatherErrorResponse(BaseModel):
    error: str
    message: str
