"""
Configuration management using Pydantic settings
"""
from pydantic_settings import BaseSettings
from typing import Dict, List, Optional
import json
from pathlib import Path

class Settings(BaseSettings):
    # API Configuration
    api_title: str = "Modern Dashboard API"
    api_version: str = "3.0.0"

    # Weather API
    openweather_api_key: str = ""
    weather_location: str = "Winston-Salem,NC,US"
    weather_units: str = "imperial"
    weather_timezone: str = "America/New_York"

    # Google Calendar
    google_calendar_client_id: str = ""
    google_calendar_client_secret: str = ""
    calendar_token_path: str = "token.json"

    # Mapbox Traffic
    mapbox_api_key: str = ""

    # RSS Feeds
    rss_feeds: Dict[str, str] = {
        "BBC News": "http://feeds.bbci.co.uk/news/rss.xml",
        "TechCrunch": "https://techcrunch.com/feed/",
        "Higher Ed": "https://www.highereddive.com/feeds/news/"
    }
    rss_items_per_feed: int = 5

    # Display Settings
    refresh_interval: int = 900  # 15 minutes in seconds
    theme: str = "dark"
    orientation: str = "landscape"

    # Cache Settings
    cache_ttl: int = 300  # 5 minutes cache

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False

# Load additional config from JSON if exists
def load_json_config():
    config_path = Path(__file__).parent / "config.json"
    if config_path.exists():
        with open(config_path, 'r') as f:
            return json.load(f)
    return {}

settings = Settings()
json_config = load_json_config()

# Export merged configuration
def get_config():
    return {
        **json_config,
        "api": {
            "title": settings.api_title,
            "version": settings.api_version
        },
        "weather": {
            "location": settings.weather_location,
            "units": settings.weather_units,
            "timezone": settings.weather_timezone
        },
        "refresh_interval": settings.refresh_interval,
        "theme": settings.theme,
        "orientation": settings.orientation
    }
