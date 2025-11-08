"""
Traffic Service - Mapbox traffic and travel time integration
"""
import os
import aiohttp
from typing import List, Dict, Any
from cachetools import TTLCache
import logging

logger = logging.getLogger(__name__)

class TrafficService:
    """Async traffic and travel time service using Mapbox"""

    def __init__(self):
        self.api_key = os.getenv('MAPBOX_API_KEY', '')
        self.cache = TTLCache(maxsize=10, ttl=300)  # 5 minute cache
        self.destinations = [
            {
                "name": "Home",
                "lat": 36.0826,
                "lng": -80.2741
            },
            {
                "name": "Office",
                "lat": 36.1000,
                "lng": -80.2500
            }
        ]

    async def get_travel_times(self) -> List[Dict[str, Any]]:
        """Get travel times to configured destinations"""
        cache_key = "traffic_times"

        if cache_key in self.cache:
            return self.cache[cache_key]

        if not self.api_key:
            logger.info("Mapbox API key not configured, using mock data")
            return self._get_mock_traffic_data()

        try:
            # In a real implementation, you would:
            # 1. Get current location
            # 2. Use Mapbox Matrix API to get travel times to destinations
            # For now, return mock data with realistic structure

            results = []
            for dest in self.destinations:
                # This would be replaced with actual API call
                results.append({
                    "name": dest["name"],
                    "duration": 25,  # minutes
                    "distance": 12.5,  # miles
                    "status": "normal"  # normal, slow, congested
                })

            self.cache[cache_key] = results
            return results

        except Exception as e:
            logger.error(f"Error fetching traffic data: {e}")
            return self._get_mock_traffic_data()

    def _get_mock_traffic_data(self) -> List[Dict[str, Any]]:
        """Generate mock traffic data"""
        return [
            {
                "name": "Home",
                "duration": 22,
                "distance": 12.5,
                "status": "normal"
            },
            {
                "name": "Downtown",
                "duration": 18,
                "distance": 8.3,
                "status": "normal"
            },
            {
                "name": "Airport",
                "duration": 45,
                "distance": 32.1,
                "status": "slow"
            }
        ]
