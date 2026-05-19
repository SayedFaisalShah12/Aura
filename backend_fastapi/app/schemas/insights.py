from pydantic import BaseModel
from typing import List, Optional

class InsightCategory(BaseModel):
    summary: str
    clothing: List[str]
    travel: List[str]
    health: List[str]
    alerts: List[str]

class WeatherInsightsResponse(BaseModel):
    location: str
    insights: InsightCategory
    aggregate_message: str
