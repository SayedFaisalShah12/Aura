from abc import ABC, abstractmethod
from typing import List
from app.schemas.weather import WeatherData

class BaseInsightGenerator(ABC):
    @abstractmethod
    def generate(self, data: WeatherData) -> List[str]:
        """Generate insights based on weather data."""
        pass
