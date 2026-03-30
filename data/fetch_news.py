from __future__ import annotations

from typing import Any, Dict, List

import requests

from app.config import Config
from utils.helpers import setup_logger

logger = setup_logger(__name__)

CRISIS_QUERY_KEYWORDS = (
    "disaster OR earthquake OR flood OR hurricane OR war OR conflict "
    "OR crisis OR explosion OR attack OR economy OR recession OR pandemic "
    "OR outbreak OR emergency OR strike OR protest"
)


def fetch_top_headlines(page_size: int = None) -> List[Dict[str, Any]]:
    count = page_size or Config.ARTICLE_COUNT

    if not Config.NEWS_API_KEY or Config.NEWS_API_KEY == "your_api_key_here":
        logger.error("NEWS_API_KEY is missing. Add it to your .env file.")
        return []

    params = {
        "q": f"({CRISIS_QUERY_KEYWORDS})",
        "language": "en",
        "sortBy": "publishedAt",
        "pageSize": min(count, 100),
        "apiKey": Config.NEWS_API_KEY,
    }

    url = Config.NEWS_API_BASE_URL.replace("/top-headlines", "/everything")
    logger.info(f"Fetching up to {count} articles from NewsAPI...")

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        if data.get("status") != "ok":
            logger.error(f"NewsAPI returned non-ok status: {data.get('message', 'Unknown error')}")
            return []

        articles = data.get("articles") or []
        logger.info(f"Successfully fetched {len(articles)} articles.")
        return articles

    except requests.exceptions.Timeout:
        logger.error("Request timed out after 10 seconds.")
    except requests.exceptions.ConnectionError:
        logger.error("Network error: could not connect to NewsAPI.")
    except requests.exceptions.HTTPError as exc:
        logger.error(f"HTTP error while fetching news: {exc}")
    except ValueError:
        logger.error("NewsAPI returned invalid JSON.")
    except Exception as exc:
        logger.error(f"Unexpected error in fetch_top_headlines: {exc}")

    return []


def parse_raw_articles(raw_articles: List[Dict[str, Any]]) -> List[Dict[str, str]]:
    cleaned: List[Dict[str, str]] = []
    seen_keys = set()

    for article in raw_articles:
        title = (article.get("title") or "").strip()
        if not title or title == "[Removed]":
            continue

        url = (article.get("url") or "").strip()
        source = article.get("source", {}).get("name") or "Unknown"
        source = source.strip() or "Unknown"

        dedupe_key = url or title.lower()
        if dedupe_key in seen_keys:
            continue
        seen_keys.add(dedupe_key)

        cleaned.append({
            "title": title,
            "description": (article.get("description") or "No description available.").strip(),
            "url": url,
            "source": source,
            "published": (article.get("publishedAt") or "").strip(),
        })

    logger.info(f"Parsed {len(cleaned)} valid articles after filtering.")
    return cleaned