"""
Weather Service - OpenWeatherMap API integration
"""
import os
import aiohttp
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any
from cachetools import TTLCache
import logging

logger = logging.getLogger(__name__)

class WeatherService:
    """Async weather data service using OpenWeatherMap API"""

    def __init__(self):
        self.api_key = os.getenv('OPENWEATHER_API_KEY', '')
        self.location = os.getenv('WEATHER_LOCATION', 'Winston-Salem,NC,US')
        self.units = os.getenv('WEATHER_UNITS', 'imperial')
        self.cache = TTLCache(maxsize=10, ttl=300)  # 5 minute cache

    async def get_weather_data(self) -> Dict[str, Any]:
        """Get current weather, forecast, and alerts"""
        cache_key = f"weather_{self.location}"

        if cache_key in self.cache:
            return self.cache[cache_key]

        if not self.api_key:
            logger.warning("No weather API key configured, using mock data")
            return self._get_mock_weather_data()

        try:
            async with aiohttp.ClientSession() as session:
                # Get coordinates
                coords = await self._get_coordinates(session)
                if not coords:
                    return self._get_mock_weather_data()

                lat, lon = coords

                # Fetch current weather and forecast concurrently
                current_task = self._fetch_current_weather(session, lat, lon)
                forecast_task = self._fetch_forecast(session, lat, lon)

                current, forecast_data = await asyncio.gather(
                    current_task, forecast_task
                )

                result = {
                    "current": current,
                    "forecast": forecast_data['daily'],
                    "hourly": forecast_data['hourly'],
                    "alerts": []
                }

                self.cache[cache_key] = result
                return result

        except Exception as e:
            logger.error(f"Weather fetch error: {e}")
            return self._get_mock_weather_data()

    async def _get_coordinates(self, session: aiohttp.ClientSession) -> Optional[tuple]:
        """Get coordinates from location string"""
        url = "https://api.openweathermap.org/geo/1.0/direct"
        params = {
            'q': self.location,
            'appid': self.api_key,
            'limit': 1
        }

        try:
            async with session.get(url, params=params) as response:
                if response.status == 200:
                    data = await response.json()
                    if data:
                        return data[0]['lat'], data[0]['lon']
        except Exception as e:
            logger.error(f"Geocoding error: {e}")
        return None

    async def _fetch_current_weather(self, session: aiohttp.ClientSession, lat: float, lon: float) -> Dict:
        """Fetch current weather conditions"""
        url = "https://api.openweathermap.org/data/2.5/weather"
        params = {
            'lat': lat,
            'lon': lon,
            'appid': self.api_key,
            'units': self.units
        }

        async with session.get(url, params=params) as response:
            data = await response.json()

            temp_unit = "°F" if self.units == "imperial" else "°C"
            wind_unit = "mph" if self.units == "imperial" else "m/s"

            return {
                "temp": round(data['main']['temp']),
                "feels_like": round(data['main']['feels_like']),
                "temp_unit": temp_unit,
                "description": data['weather'][0]['description'].title(),
                "icon": data['weather'][0]['icon'],
                "humidity": data['main']['humidity'],
                "wind_speed": round(data['wind']['speed']),
                "wind_unit": wind_unit,
                "pressure": data['main']['pressure'],
                "visibility": data.get('visibility', 0) // 1000,  # Convert to km
                "clouds": data.get('clouds', {}).get('all', 0)
            }

    async def _fetch_forecast(self, session: aiohttp.ClientSession, lat: float, lon: float) -> Dict:
        """Fetch 5-day forecast"""
        url = "https://api.openweathermap.org/data/2.5/forecast"
        params = {
            'lat': lat,
            'lon': lon,
            'appid': self.api_key,
            'units': self.units
        }

        async with session.get(url, params=params) as response:
            data = await response.json()

            # Process hourly (next 12 hours)
            hourly = []
            for item in data['list'][:12]:
                hourly.append({
                    "time": datetime.fromtimestamp(item['dt']).strftime("%I %p"),
                    "temp": round(item['main']['temp']),
                    "icon": item['weather'][0]['icon'],
                    "description": item['weather'][0]['description']
                })

            # Process daily forecast (group by day)
            daily_data = {}
            for item in data['list']:
                date = datetime.fromtimestamp(item['dt']).date()
                if date not in daily_data:
                    daily_data[date] = {
                        "temps": [],
                        "icons": [],
                        "descriptions": []
                    }
                daily_data[date]['temps'].append(item['main']['temp'])
                daily_data[date]['icons'].append(item['weather'][0]['icon'])
                daily_data[date]['descriptions'].append(item['weather'][0]['description'])

            daily = []
            for date, values in list(daily_data.items())[:5]:
                daily.append({
                    "day": date.strftime("%a"),
                    "date": date.strftime("%b %d"),
                    "temp_high": round(max(values['temps'])),
                    "temp_low": round(min(values['temps'])),
                    "icon": max(set(values['icons']), key=values['icons'].count),
                    "description": max(set(values['descriptions']), key=values['descriptions'].count)
                })

            return {
                "hourly": hourly,
                "daily": daily
            }

    def _get_mock_weather_data(self) -> Dict[str, Any]:
        """Mock weather data for testing"""
        return {
            "current": {
                "temp": 72,
                "feels_like": 70,
                "temp_unit": "°F",
                "description": "Partly Cloudy",
                "icon": "02d",
                "humidity": 65,
                "wind_speed": 8,
                "wind_unit": "mph",
                "pressure": 1013,
                "visibility": 10,
                "clouds": 40
            },
            "forecast": [
                {
                    "day": "Mon",
                    "date": "Jan 15",
                    "temp_high": 75,
                    "temp_low": 55,
                    "icon": "01d",
                    "description": "Sunny"
                },
                {
                    "day": "Tue",
                    "date": "Jan 16",
                    "temp_high": 73,
                    "temp_low": 54,
                    "icon": "02d",
                    "description": "Partly Cloudy"
                },
                {
                    "day": "Wed",
                    "date": "Jan 17",
                    "temp_high": 70,
                    "temp_low": 52,
                    "icon": "10d",
                    "description": "Rain"
                },
                {
                    "day": "Thu",
                    "date": "Jan 18",
                    "temp_high": 68,
                    "temp_low": 50,
                    "icon": "04d",
                    "description": "Cloudy"
                },
                {
                    "day": "Fri",
                    "date": "Jan 19",
                    "temp_high": 71,
                    "temp_low": 53,
                    "icon": "03d",
                    "description": "Scattered Clouds"
                }
            ],
            "hourly": [
                {"time": "02 PM", "temp": 72, "icon": "02d", "description": "partly cloudy"},
                {"time": "03 PM", "temp": 73, "icon": "02d", "description": "partly cloudy"},
                {"time": "04 PM", "temp": 74, "icon": "01d", "description": "sunny"},
                {"time": "05 PM", "temp": 72, "icon": "01d", "description": "sunny"},
                {"time": "06 PM", "temp": 69, "icon": "02d", "description": "partly cloudy"},
                {"time": "07 PM", "temp": 66, "icon": "02n", "description": "clear"},
                {"time": "08 PM", "temp": 64, "icon": "01n", "description": "clear"},
                {"time": "09 PM", "temp": 62, "icon": "01n", "description": "clear"}
            ],
            "alerts": []
        }

# Import asyncio at module level
import asyncio
