from __future__ import annotations

import time
from typing import Dict, List

import pandas as pd

from app.config import Config
from core.pipeline import filter_by_category, get_top_urgent, run_pipeline
from schemas.news_schema import NewsItem
from utils.helpers import category_icon, setup_logger, urgency_badge

logger = setup_logger(__name__)

_CACHE_ITEMS: List[NewsItem] = []
_CACHE_TS: float = 0.0
_CACHE_COUNT: int = 0
_CACHE_TTL_SECONDS: int = 300


class NewsService:

    def get_all_news(self, article_count: int = None, force_refresh: bool = False) -> List[NewsItem]:
        global _CACHE_ITEMS, _CACHE_TS, _CACHE_COUNT

        count = article_count or Config.ARTICLE_COUNT
        now = time.time()

        cache_valid = (
            not force_refresh
            and _CACHE_ITEMS
            and _CACHE_COUNT == count
            and (now - _CACHE_TS) < _CACHE_TTL_SECONDS
        )

        if cache_valid:
            logger.info("NewsService: Returning cached news items.")
            return list(_CACHE_ITEMS)

        logger.info("NewsService: Requesting fresh data from pipeline...")
        try:
            items = run_pipeline(article_count=count)
            _CACHE_ITEMS = list(items)
            _CACHE_TS = now
            _CACHE_COUNT = count
            logger.info(f"NewsService: Received {len(items)} items.")
            return items
        except Exception as exc:
            logger.error(f"NewsService: Pipeline failed — {exc}")
            return []

    def clear_cache(self) -> None:
        global _CACHE_ITEMS, _CACHE_TS, _CACHE_COUNT
        _CACHE_ITEMS = []
        _CACHE_TS = 0.0
        _CACHE_COUNT = 0

    def get_top_urgent_news(self, news_items: List[NewsItem], n: int = None) -> List[NewsItem]:
        count = n or Config.TOP_N_URGENT
        return get_top_urgent(news_items, n=count)

    def get_filtered_news(self, news_items: List[NewsItem], category: str) -> List[NewsItem]:
        return filter_by_category(news_items, category)

    def get_category_summary(self, news_items: List[NewsItem]) -> Dict[str, int]:
        summary: Dict[str, int] = {cat: 0 for cat in Config.CATEGORIES}
        for item in news_items:
            if item.category in summary:
                summary[item.category] += 1
        return summary

    def to_dataframe(self, news_items: List[NewsItem]) -> pd.DataFrame:
        if not news_items:
            return pd.DataFrame()

        rows = []
        for item in news_items:
            rows.append({
                "Category": f"{category_icon(item.category)} {item.category}",
                "Headline": item.title,
                "Source": item.source,
                "Urgency": urgency_badge(item.urgency),
                "Score": item.urgency,
                "Published": item.published,
                "Location": item.location or "Unknown",  # 🔥 NEW
                "URL": item.url,
            })

        return pd.DataFrame(rows)

    def get_stats(self, news_items: List[NewsItem]) -> Dict[str, int]:
        total = len(news_items)
        critical = sum(1 for item in news_items if item.urgency >= 80)
        high = sum(1 for item in news_items if 55 <= item.urgency < 80)
        avg_urgency = int(sum(item.urgency for item in news_items) / total) if total else 0

        return {
            "total": total,
            "critical": critical,
            "high": high,
            "avg_urgency": avg_urgency,
        }

    #  NEW FUNCTION (clean API layer)
    def get_top_news(self, article_count: int = None, limit: int = 10) -> List[NewsItem]:
        items = self.get_all_news(article_count=article_count)
        return items[:limit]