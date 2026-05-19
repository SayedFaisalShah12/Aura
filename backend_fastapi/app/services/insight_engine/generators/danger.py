from typing import List
from app.schemas.weather import WeatherData
from app.services.insight_engine.generators.base import BaseInsightGenerator

class DangerGenerator(BaseInsightGenerator):
    def generate(self, data: WeatherData) -> List[str]:
        alerts = []
        condition = data.condition_text.lower()
        
        if "storm" in condition or "thunder" in condition:
            alerts.append("SEVERE: Thunderstorms detected. Seek indoor shelter immediately.")
            
        if data.wind_kph > 70:
            alerts.append(f"SEVERE: Gale-force winds ({data.wind_kph} km/h). Stay away from trees and power lines.")
            
        if data.temperature_c > 40:
            alerts.append("SEVERE: Extreme heat warning. High risk of heatstroke.")
            
        if data.temperature_c < -15:
            alerts.append("SEVERE: Extreme cold warning. High risk of frostbite.")
            
        return alerts
