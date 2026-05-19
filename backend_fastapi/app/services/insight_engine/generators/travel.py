from typing import List
from app.schemas.weather import WeatherData
from app.services.insight_engine.generators.base import BaseInsightGenerator

class TravelGenerator(BaseInsightGenerator):
    def generate(self, data: WeatherData) -> List[str]:
        warnings = []
        condition = data.condition_text.lower()
        wind = data.wind_kph
        
        if "fog" in condition or "mist" in condition:
            warnings.append("Visibility may be low. Drive carefully and use fog lights.")
        
        if "rain" in condition and data.precip_mm > 5.0:
            warnings.append("Heavy rain expected. Expect slippery roads and potential delays.")
            
        if "snow" in condition or "ice" in condition:
            warnings.append("Roads may be icy. Avoid non-essential long-distance travel.")
            
        if wind > 40:
            warnings.append(f"Strong winds at {wind} km/h. Be cautious if driving high-profile vehicles.")
            
        if not warnings:
            warnings.append("No significant weather-related travel disruptions expected.")
            
        return warnings
