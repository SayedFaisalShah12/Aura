from typing import List
from app.schemas.weather import WeatherData
from app.services.insight_engine.generators.base import BaseInsightGenerator

class ClothingGenerator(BaseInsightGenerator):
    def generate(self, data: WeatherData) -> List[str]:
        recommendations = []
        temp = data.temperature_c
        
        if temp < 5:
            recommendations.append("Wear a heavy winter coat, gloves, and a scarf.")
        elif temp < 15:
            recommendations.append("A warm jacket or sweater is recommended.")
        elif temp < 22:
            recommendations.append("Perfect weather for a light jacket or long sleeves.")
        else:
            recommendations.append("Light, breathable clothing is best for this weather.")
            
        condition = data.condition_text.lower()
        if "rain" in condition or "drizzle" in condition:
            recommendations.append("Don't forget a waterproof jacket or umbrella.")
        elif "snow" in condition:
            recommendations.append("Wear waterproof and insulated boots.")
            
        return recommendations
