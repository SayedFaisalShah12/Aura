from fastapi import APIRouter, Query, HTTPException, status
from app.schemas.weather import StandardWeatherResponse, WeatherErrorResponse
from app.services.weather_service import WeatherService

router = APIRouter()
weather_service = WeatherService()

@router.get("/current", response_model=StandardWeatherResponse, responses={502: {"model": WeatherErrorResponse}})
async def get_current_weather(
    lat: float = Query(..., description="Latitude of the location"),
    lon: float = Query(..., description="Longitude of the location"),
    provider: str = Query("openweather", description="Preferred weather provider (openweather or weatherapi)")
):
    """
    Get current weather for a specific latitude and longitude.
    Includes caching and automatic failover between providers.
    """
    try:
        data = await weather_service.get_current_weather(lat, lon, provider)
        return data
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=str(e)
        )

from app.schemas.insights import WeatherInsightsResponse
from app.services.insight_engine.engine import WeatherInsightEngine

engine = WeatherInsightEngine()

@router.get("/insights", response_model=WeatherInsightsResponse)
async def get_weather_insights(
    lat: float = Query(..., description="Latitude"),
    lon: float = Query(..., description="Longitude")
):
    """
    Get rule-based AI weather insights (clothing, travel, health, danger).
    """
    try:
        # 1. Fetch current weather from the primary service
        weather_data = await weather_service.get_current_weather(lat, lon)
        
        # 2. Feed weather data into the insight engine
        insights = engine.generate_insights(weather_data)
        
        return insights
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to generate insights: {str(e)}"
        )
