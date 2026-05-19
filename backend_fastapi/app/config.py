from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    PROJECT_NAME: str = "Aura Weather API"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    
    # CORS setup
    BACKEND_CORS_ORIGINS: List[str] = ["*"]  # Restrict this in production
    
    # Database
    MONGODB_URL: str = "mongodb://localhost:27017"
    DATABASE_NAME: str = "aura_weather"
    
    # AI Engine
    GEMINI_API_KEY: str = ""
    
    # Weather APIs
    OPENWEATHER_API_KEY: str = ""
    WEATHERAPI_KEY: str = ""

    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
