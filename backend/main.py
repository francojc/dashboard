"""
Modern Dashboard Backend API
FastAPI-based REST API for dashboard data services
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
import os
from datetime import datetime, timedelta
import asyncio
from contextlib import asynccontextmanager

from services.weather_service import WeatherService
from services.calendar_service import CalendarService
from services.rss_service import RSSService
from services.traffic_service import TrafficService
from config import settings

# Background task manager
class BackgroundTasks:
    def __init__(self):
        self.tasks = []
        self.running = False

    async def start(self):
        self.running = True
        # Start background refresh tasks
        self.tasks.append(asyncio.create_task(self.refresh_data()))

    async def stop(self):
        self.running = False
        for task in self.tasks:
            task.cancel()

    async def refresh_data(self):
        """Refresh all data periodically"""
        while self.running:
            try:
                # Refresh every 15 minutes
                await asyncio.sleep(900)
                # Trigger cache refresh for all services
                print("Background refresh triggered")
            except Exception as e:
                print(f"Background refresh error: {e}")

background_tasks = BackgroundTasks()

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    await background_tasks.start()
    yield
    # Shutdown
    await background_tasks.stop()

# Initialize FastAPI app
app = FastAPI(
    title="Modern Dashboard API",
    description="REST API for universal dashboard services",
    version="3.0.0",
    lifespan=lifespan
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
weather_service = WeatherService()
calendar_service = CalendarService()
rss_service = RSSService()
traffic_service = TrafficService()

# Response Models
class WeatherResponse(BaseModel):
    current: Dict[str, Any]
    forecast: List[Dict[str, Any]]
    hourly: List[Dict[str, Any]]
    alerts: List[Dict[str, Any]]

class CalendarEvent(BaseModel):
    id: str
    title: str
    start: datetime
    end: datetime
    calendar_name: str
    color: str
    all_day: bool

class RSSArticle(BaseModel):
    title: str
    link: str
    summary: str
    source: str
    published: Optional[datetime]

class TrafficDestination(BaseModel):
    name: str
    duration: int
    distance: float
    status: str

class HealthResponse(BaseModel):
    status: str
    timestamp: datetime
    services: Dict[str, bool]

# API Endpoints

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "name": "Modern Dashboard API",
        "version": "3.0.0",
        "docs": "/docs"
    }

@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.now(),
        "services": {
            "weather": True,
            "calendar": True,
            "rss": True,
            "traffic": True
        }
    }

@app.get("/api/weather", response_model=WeatherResponse)
async def get_weather():
    """Get current weather and forecast data"""
    try:
        data = await weather_service.get_weather_data()
        return data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/calendar/events", response_model=List[CalendarEvent])
async def get_calendar_events(days: int = 7):
    """Get upcoming calendar events"""
    try:
        events = await calendar_service.get_upcoming_events(days)
        return events
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/rss/articles", response_model=List[RSSArticle])
async def get_rss_articles():
    """Get latest RSS feed articles"""
    try:
        articles = await rss_service.get_articles()
        return articles
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/traffic/destinations", response_model=List[TrafficDestination])
async def get_traffic():
    """Get traffic data for configured destinations"""
    try:
        destinations = await traffic_service.get_travel_times()
        return destinations
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/dashboard")
async def get_dashboard_data():
    """Get all dashboard data in a single request"""
    try:
        # Fetch all data concurrently
        weather_task = weather_service.get_weather_data()
        calendar_task = calendar_service.get_upcoming_events(7)
        rss_task = rss_service.get_articles()
        traffic_task = traffic_service.get_travel_times()

        weather, calendar, rss, traffic = await asyncio.gather(
            weather_task,
            calendar_task,
            rss_task,
            traffic_task,
            return_exceptions=True
        )

        return {
            "weather": weather if not isinstance(weather, Exception) else None,
            "calendar": calendar if not isinstance(calendar, Exception) else [],
            "rss": rss if not isinstance(rss, Exception) else [],
            "traffic": traffic if not isinstance(traffic, Exception) else [],
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
