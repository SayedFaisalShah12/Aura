import httpx
import logging
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
from app.config import settings
from app.schemas.weather import StandardWeatherResponse, WeatherCoordinates, WeatherData
from fastapi import HTTPException, status

logger = logging.getLogger(__name__)

class WeatherAPIClient:
    def __init__(self):
        self.openweather_key = settings.OPENWEATHER_API_KEY
        self.weatherapi_key = settings.WEATHERAPI_KEY

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
        retry=retry_if_exception_type((httpx.RequestError, httpx.TimeoutException)),
        reraise=True
    )
    async def fetch_openweather(self, lat: float, lon: float) -> StandardWeatherResponse:
        if not self.openweather_key:
            logger.warning("OpenWeather API key missing. Using mock data.")
            return self._mock_response(lat, lon, "OpenWeatherMap")

        url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={self.openweather_key}&units=metric"
        
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(url)
            
            if response.status_code != 200:
                logger.error(f"OpenWeather API Error: {response.text}")
                raise HTTPException(
                    status_code=status.HTTP_502_BAD_GATEWAY,
                    detail="Failed to fetch data from OpenWeather provider"
                )
                
            data = response.json()
            return StandardWeatherResponse(
                source="OpenWeatherMap",
                location_name=data.get("name", "Unknown"),
                coordinates=WeatherCoordinates(lat=lat, lon=lon),
                current=WeatherData(
                    temperature_c=data["main"]["temp"],
                    condition_text=data["weather"][0]["description"].title(),
                    humidity=data["main"]["humidity"],
                    wind_kph=data["wind"]["speed"] * 3.6, # Convert m/s to km/h
                    feels_like_c=data["main"]["feels_like"],
                    is_day=True # OpenWeather requires extra logic for day/night
                )
            )

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
        retry=retry_if_exception_type((httpx.RequestError, httpx.TimeoutException)),
        reraise=True
    )
    async def fetch_weatherapi(self, lat: float, lon: float) -> StandardWeatherResponse:
        if not self.weatherapi_key:
            logger.warning("WeatherAPI key missing. Using mock data.")
            return self._mock_response(lat, lon, "WeatherAPI")

        url = f"http://api.weatherapi.com/v1/current.json?key={self.weatherapi_key}&q={lat},{lon}"
        
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(url)
            
            if response.status_code != 200:
                logger.error(f"WeatherAPI Error: {response.text}")
                raise HTTPException(
                    status_code=status.HTTP_502_BAD_GATEWAY,
                    detail="Failed to fetch data from WeatherAPI provider"
                )
                
            data = response.json()
            return StandardWeatherResponse(
                source="WeatherAPI",
                location_name=data["location"]["name"],
                coordinates=WeatherCoordinates(lat=lat, lon=lon),
                current=WeatherData(
                    temperature_c=data["current"]["temp_c"],
                    condition_text=data["current"]["condition"]["text"],
                    humidity=data["current"]["humidity"],
                    wind_kph=data["current"]["wind_kph"],
                    feels_like_c=data["current"]["feelslike_c"],
                    is_day=data["current"]["is_day"] == 1
                )
            )

    def _mock_response(self, lat: float, lon: float, source: str) -> StandardWeatherResponse:
        return StandardWeatherResponse(
            source=source,
            location_name="Mock City",
            coordinates=WeatherCoordinates(lat=lat, lon=lon),
            current=WeatherData(
                temperature_c=22.5,
                condition_text="Partly Cloudy",
                humidity=60,
                wind_kph=15.0,
                feels_like_c=24.0,
                is_day=True
            )
        )
