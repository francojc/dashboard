"""
RSS Service - RSS feed aggregation
"""
import os
import feedparser
import aiohttp
from datetime import datetime
from typing import List, Dict, Any
from cachetools import TTLCache
import logging
import asyncio

logger = logging.getLogger(__name__)

class RSSService:
    """Async RSS feed service"""

    def __init__(self):
        self.feeds = {
            "BBC News": "http://feeds.bbci.co.uk/news/rss.xml",
            "TechCrunch": "https://techcrunch.com/feed/",
            "Higher Ed": "https://www.highereddive.com/feeds/news/",
            "The Chronicle": "https://www.chronicle.com/section/news/feed"
        }
        self.items_per_feed = int(os.getenv('RSS_ITEMS_PER_FEED', '5'))
        self.cache = TTLCache(maxsize=10, ttl=900)  # 15 minute cache

    async def get_articles(self) -> List[Dict[str, Any]]:
        """Fetch and aggregate articles from all RSS feeds"""
        cache_key = "rss_articles"

        if cache_key in self.cache:
            return self.cache[cache_key]

        try:
            tasks = [
                self._fetch_feed(source, url)
                for source, url in self.feeds.items()
            ]

            feed_results = await asyncio.gather(*tasks, return_exceptions=True)

            # Aggregate all articles
            all_articles = []
            for result in feed_results:
                if isinstance(result, list):
                    all_articles.extend(result)

            # Sort by published date (most recent first)
            all_articles.sort(
                key=lambda x: x.get('published') or datetime.min,
                reverse=True
            )

            # Limit total articles
            articles = all_articles[:50]

            self.cache[cache_key] = articles
            return articles

        except Exception as e:
            logger.error(f"Error aggregating RSS feeds: {e}")
            return self._get_mock_rss_data()

    async def _fetch_feed(self, source: str, url: str) -> List[Dict[str, Any]]:
        """Fetch a single RSS feed"""
        try:
            # Use feedparser in executor since it's synchronous
            loop = asyncio.get_event_loop()
            feed = await loop.run_in_executor(None, feedparser.parse, url)

            articles = []
            for entry in feed.entries[:self.items_per_feed]:
                # Parse published date
                published = None
                if hasattr(entry, 'published_parsed') and entry.published_parsed:
                    published = datetime(*entry.published_parsed[:6])

                articles.append({
                    "title": entry.get('title', 'No Title'),
                    "link": entry.get('link', ''),
                    "summary": entry.get('summary', '')[:200] + '...' if entry.get('summary', '') else '',
                    "source": source,
                    "published": published
                })

            logger.info(f"Fetched {len(articles)} articles from {source}")
            return articles

        except Exception as e:
            logger.error(f"Error fetching feed {source}: {e}")
            return []

    def _get_mock_rss_data(self) -> List[Dict[str, Any]]:
        """Generate mock RSS data for testing"""
        return [
            {
                "title": "Breaking: Tech Giants Announce Major AI Partnership",
                "link": "https://example.com/article1",
                "summary": "Major technology companies have formed an unprecedented partnership to develop next-generation AI technologies...",
                "source": "TechCrunch",
                "published": datetime.now()
            },
            {
                "title": "Global Markets Surge on Economic Recovery Signs",
                "link": "https://example.com/article2",
                "summary": "Stock markets worldwide showed significant gains today as investors reacted positively to new economic data...",
                "source": "BBC News",
                "published": datetime.now()
            },
            {
                "title": "Universities Embrace Hybrid Learning Models",
                "link": "https://example.com/article3",
                "summary": "Higher education institutions are permanently adopting flexible learning approaches developed during recent years...",
                "source": "Higher Ed",
                "published": datetime.now()
            },
            {
                "title": "Climate Scientists Report Breakthrough in Carbon Capture",
                "link": "https://example.com/article4",
                "summary": "Researchers announce a new method for capturing atmospheric carbon that could revolutionize climate change efforts...",
                "source": "BBC News",
                "published": datetime.now()
            },
            {
                "title": "Education Technology Investment Reaches Record Highs",
                "link": "https://example.com/article5",
                "summary": "Venture capital funding for educational technology startups has reached unprecedented levels this quarter...",
                "source": "The Chronicle",
                "published": datetime.now()
            },
            {
                "title": "New Cybersecurity Framework Released for Institutions",
                "link": "https://example.com/article6",
                "summary": "Government agencies unveil comprehensive cybersecurity guidelines designed to protect critical infrastructure...",
                "source": "TechCrunch",
                "published": datetime.now()
            }
        ]
