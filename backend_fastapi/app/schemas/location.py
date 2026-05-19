from pydantic import BaseModel
from typing import Optional

class LocationCreate(BaseModel):
    user_id: str
    name: str
    lat: float
    lon: float

class LocationResponse(BaseModel):
    id: str
    user_id: str
    name: str
    lat: float
    lon: float

    class Config:
        from_attributes = True
