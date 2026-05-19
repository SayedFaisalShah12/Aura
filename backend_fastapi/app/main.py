import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.config import settings
from app.database.database import connect_to_mongo, close_mongo_connection
from app.routers.weather import router as weather_router
from app.routers.users import router as users_router
from app.routers.locations import router as locations_router

# Setup basic logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup actions
    logger.info("Starting up Aura FastAPI Application...")
    await connect_to_mongo()
    yield
    # Shutdown actions
    logger.info("Shutting down Aura FastAPI Application...")
    await close_mongo_connection()

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="AI-powered weather intelligence backend",
    version=settings.VERSION,
    lifespan=lifespan
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global Error Handler
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Global exception: {exc}")
    return JSONResponse(
        status_code=500,
        content={"message": "An unexpected error occurred. Please try again later."},
    )

# Routers
app.include_router(weather_router, prefix=f"{settings.API_V1_STR}/weather", tags=["weather"])
app.include_router(users_router, prefix=f"{settings.API_V1_STR}/users", tags=["users"])
app.include_router(locations_router, prefix=f"{settings.API_V1_STR}/locations", tags=["locations"])

@app.get("/")
async def root():
    return {
        "message": "Welcome to Aura Weather Platform API",
        "docs_url": "/docs",
        "redoc_url": "/redoc"
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
