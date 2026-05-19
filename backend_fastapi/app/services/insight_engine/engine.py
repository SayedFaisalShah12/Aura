from app.schemas.weather import StandardWeatherResponse
from app.schemas.insights import WeatherInsightsResponse, InsightCategory
from app.services.insight_engine.generators.clothing import ClothingGenerator
from app.services.insight_engine.generators.travel import TravelGenerator
from app.services.insight_engine.generators.health import HealthGenerator
from app.services.insight_engine.generators.danger import DangerGenerator
from app.services.insight_engine.generators.summary import SummaryGenerator

class WeatherInsightEngine:
    def __init__(self):
        self.summary_gen = SummaryGenerator()
        self.clothing_gen = ClothingGenerator()
        self.travel_gen = TravelGenerator()
        self.health_gen = HealthGenerator()
        self.danger_gen = DangerGenerator()

    def generate_insights(self, weather_data: StandardWeatherResponse) -> WeatherInsightsResponse:
        """Run all rule-based generators and aggregate the insights."""
        data = weather_data.current
        
        summary_list = self.summary_gen.generate(data)
        alerts = self.danger_gen.generate(data)
        
        # Build aggregate message based on severity
        if alerts:
            aggregate_message = "CRITICAL WEATHER ALERTS ISSUED. " + " ".join(alerts)
        else:
            aggregate_message = summary_list[0]
            
        insights = InsightCategory(
            summary=summary_list[0],
            clothing=self.clothing_gen.generate(data),
            travel=self.travel_gen.generate(data),
            health=self.health_gen.generate(data),
            alerts=alerts
        )
        
        return WeatherInsightsResponse(
            location=weather_data.location_name,
            insights=insights,
            aggregate_message=aggregate_message
        )
