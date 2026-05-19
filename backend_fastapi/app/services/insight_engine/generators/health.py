from typing import List
from app.schemas.weather import WeatherData
from app.services.insight_engine.generators.base import BaseInsightGenerator

class HealthGenerator(BaseInsightGenerator):
    def generate(self, data: WeatherData) -> List[str]:
        health = []
        
        # Hydration
        if data.temperature_c > 30 or data.humidity < 30:
            health.append("High temperature/low humidity. Remember to drink plenty of water to stay hydrated.")
            
        # UV Index
        if data.is_day:
            if data.uv_index > 7:
                health.append("Very high UV levels. Avoid prolonged sun exposure and apply SPF 50+ sunscreen.")
            elif data.uv_index > 3:
                health.append("Moderate UV levels. Sunscreen and sunglasses are recommended.")
                
        # Humidity
        if data.humidity > 85 and data.temperature_c > 25:
            health.append("High humidity may make it feel hotter and uncomfortable. Limit strenuous outdoor activities.")
            
        if not health:
            health.append("No specific health alerts for current weather conditions.")
            
        return health
