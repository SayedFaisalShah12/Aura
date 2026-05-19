from typing import List
from app.schemas.weather import WeatherData
from app.services.insight_engine.generators.base import BaseInsightGenerator

class SummaryGenerator(BaseInsightGenerator):
    def generate(self, data: WeatherData) -> List[str]:
        condition = data.condition_text.lower()
        temp = data.temperature_c
        
        summary = f"It is currently {temp}°C with {condition}."
        
        if data.feels_like_c > temp + 2:
            summary += f" It feels significantly warmer at {data.feels_like_c}°C."
        elif data.feels_like_c < temp - 2:
            summary += f" Wind chill makes it feel like {data.feels_like_c}°C."
            
        if data.is_day:
            summary += " Enjoy the rest of your day."
        else:
            summary += " Have a good night."
            
        return [summary]
