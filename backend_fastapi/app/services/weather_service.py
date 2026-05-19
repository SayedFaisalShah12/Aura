import time
import logging
from typing import Dict, Tuple, Optional
from app.services.weather_client import WeatherAPIClient
from app.schemas.weather import StandardWeatherResponse

logger = logging.getLogger(__name__)

class WeatherCache:
    """Simple in-memory TTL Cache for weather data to prevent rate limits."""
    def __init__(self, ttl_seconds: int = 600):
        self.ttl = ttl_seconds
        self.cache: Dict[str, Tuple[float, StandardWeatherResponse]] = {}

    def get(self, key: str) -> Optional[StandardWeatherResponse]:
        if key in self.cache:
            timestamp, data = self.cache[key]
            if time.time() - timestamp < self.ttl:
                logger.info(f"Cache hit for key: {key}")
                return data
            else:
                logger.info(f"Cache expired for key: {key}")
                del self.cache[key]
        return None

    def set(self, key: str, data: StandardWeatherResponse):
        self.cache[key] = (time.time(), data)

# Global cache instance
weather_cache = WeatherCache(ttl_seconds=300) # 5 minutes TTL

class WeatherService:
    def __init__(self):
        self.client = WeatherAPIClient()
        self.cache = weather_cache

    async def get_current_weather(self, lat: float, lon: float, provider: str = "openweather") -> StandardWeatherResponse:
        # Round coordinates for caching to prevent minor GPS variations from busting cache
        cache_key = f"{provider}_{round(lat, 2)}_{round(lon, 2)}"
        
        cached_data = self.cache.get(cache_key)
        if cached_data:
            return cached_data

        try:
            if provider.lower() == "weatherapi":
                data = await self.client.fetch_weatherapi(lat, lon)
            else:
                data = await self.client.fetch_openweather(lat, lon)
            
            self.cache.set(cache_key, data)
            return data
            
        except Exception as e:
            logger.error(f"Error fetching weather from {provider}: {e}")
            # Fallback to secondary provider if primary fails
            fallback_provider = "weatherapi" if provider.lower() == "openweather" else "openweather"
            logger.info(f"Attempting fallback to {fallback_provider}")
            
            if fallback_provider == "weatherapi":
                fallback_data = await self.client.fetch_weatherapi(lat, lon)
            else:
                fallback_data = await self.client.fetch_openweather(lat, lon)
                
            self.cache.set(cache_key, fallback_data)
            return fallback_data
