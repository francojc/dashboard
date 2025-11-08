"""
Calendar Service - Google Calendar API integration
"""
import os
from datetime import datetime, timedelta
from typing import List, Dict, Optional, Any
from cachetools import TTLCache
import logging
import json
from pathlib import Path

logger = logging.getLogger(__name__)

class CalendarService:
    """Async calendar service for Google Calendar integration"""

    def __init__(self):
        self.client_id = os.getenv('GOOGLE_CALENDAR_CLIENT_ID', '')
        self.client_secret = os.getenv('GOOGLE_CALENDAR_CLIENT_SECRET', '')
        self.token_path = Path(__file__).parent.parent.parent / 'token.json'
        self.cache = TTLCache(maxsize=10, ttl=300)  # 5 minute cache
        self.service = None
        self._initialize_service()

    def _initialize_service(self):
        """Initialize Google Calendar service if credentials are available"""
        if not self.client_id or not self.client_secret:
            logger.info("Google Calendar not configured, will use mock data")
            return

        try:
            from google.auth.transport.requests import Request
            from google.oauth2.credentials import Credentials
            from googleapiclient.discovery import build

            if self.token_path.exists():
                creds = Credentials.from_authorized_user_file(
                    str(self.token_path),
                    ['https://www.googleapis.com/auth/calendar.readonly']
                )

                if creds and creds.valid:
                    self.service = build('calendar', 'v3', credentials=creds)
                    logger.info("Google Calendar service initialized successfully")
                elif creds and creds.expired and creds.refresh_token:
                    try:
                        creds.refresh(Request())
                        # Save refreshed credentials
                        with open(self.token_path, 'w') as token:
                            token.write(creds.to_json())
                        self.service = build('calendar', 'v3', credentials=creds)
                        logger.info("Google Calendar credentials refreshed")
                    except Exception as e:
                        logger.warning(f"Failed to refresh credentials: {e}")

        except Exception as e:
            logger.error(f"Calendar service initialization error: {e}")

    async def get_upcoming_events(self, days: int = 7) -> List[Dict[str, Any]]:
        """Get upcoming calendar events for the next N days"""
        cache_key = f"calendar_events_{days}"

        if cache_key in self.cache:
            return self.cache[cache_key]

        if not self.service:
            return self._get_mock_calendar_data(days)

        try:
            now = datetime.utcnow()
            time_min = now.isoformat() + 'Z'
            time_max = (now + timedelta(days=days)).isoformat() + 'Z'

            events_result = self.service.events().list(
                calendarId='primary',
                timeMin=time_min,
                timeMax=time_max,
                maxResults=50,
                singleEvents=True,
                orderBy='startTime'
            ).execute()

            events = events_result.get('items', [])
            formatted_events = []

            for event in events:
                start = event['start'].get('dateTime', event['start'].get('date'))
                end = event['end'].get('dateTime', event['end'].get('date'))

                # Parse datetime
                if 'T' in start:
                    start_dt = datetime.fromisoformat(start.replace('Z', '+00:00'))
                    end_dt = datetime.fromisoformat(end.replace('Z', '+00:00'))
                    all_day = False
                else:
                    start_dt = datetime.fromisoformat(start)
                    end_dt = datetime.fromisoformat(end)
                    all_day = True

                formatted_events.append({
                    "id": event['id'],
                    "title": event.get('summary', 'No Title'),
                    "start": start_dt.isoformat(),
                    "end": end_dt.isoformat(),
                    "calendar_name": "Personal",
                    "color": "#4285F4",
                    "all_day": all_day
                })

            self.cache[cache_key] = formatted_events
            return formatted_events

        except Exception as e:
            logger.error(f"Error fetching calendar events: {e}")
            return self._get_mock_calendar_data(days)

    def _get_mock_calendar_data(self, days: int) -> List[Dict[str, Any]]:
        """Generate mock calendar data for testing"""
        now = datetime.now()
        events = []

        # Generate some sample events
        sample_events = [
            {"title": "Team Meeting", "duration": 1, "color": "#4285F4"},
            {"title": "Project Review", "duration": 2, "color": "#0F9D58"},
            {"title": "Client Call", "duration": 1, "color": "#F4B400"},
            {"title": "Lunch Break", "duration": 1, "color": "#DB4437"},
            {"title": "Design Review", "duration": 1.5, "color": "#AB47BC"},
            {"title": "Code Review", "duration": 1, "color": "#00ACC1"},
            {"title": "Sprint Planning", "duration": 2, "color": "#FF7043"}
        ]

        for i in range(min(days * 2, 14)):
            event_template = sample_events[i % len(sample_events)]
            start_time = now + timedelta(days=i // 2, hours=9 + (i % 3) * 2)
            end_time = start_time + timedelta(hours=event_template["duration"])

            events.append({
                "id": f"mock_event_{i}",
                "title": event_template["title"],
                "start": start_time.isoformat(),
                "end": end_time.isoformat(),
                "calendar_name": "Work Calendar",
                "color": event_template["color"],
                "all_day": False
            })

        return events
