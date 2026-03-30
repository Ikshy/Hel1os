from typing import List

from data.fetch_news import fetch_top_headlines, parse_raw_articles
from processing.classifier import classify_article
from processing.urgency import calculate_urgency
from processing.location_extractor import extract_location  # 🔥 NEW

from schemas.news_schema import NewsItem
from utils.helpers import setup_logger, format_published_date

logger = setup_logger(__name__)


def run_pipeline(article_count: int = 30) -> List[NewsItem]:
    logger.info("=" * 50)
    logger.info("HELIOS Pipeline started.")
    logger.info("=" * 50)

    # --- Step 1: Fetch ---
    raw_articles = fetch_top_headlines(page_size=article_count)
    if not raw_articles:
        logger.warning("No articles fetched. Pipeline stopped early.")
        return []

    # --- Step 2: Parse ---
    parsed_articles = parse_raw_articles(raw_articles)
    if not parsed_articles:
        logger.warning("No valid articles after parsing. Pipeline stopped.")
        return []

    news_items: List[NewsItem] = []

    for article in parsed_articles:
        title = article["title"]
        description = article["description"]

        # --- Step 3: Classification ---
        category = classify_article(title, description)

        # --- Step 4: Urgency ---
        urgency = calculate_urgency(title, description)

        #  NEW: LOCATION EXTRACTION
        location = extract_location(f"{title} {description}")

        # --- Build News Object ---
        item = NewsItem(
            title=title,
            description=description,
            url=article["url"],
            source=article["source"],
            published=format_published_date(article["published"]),
            category=category,
            urgency=urgency,
            location=location,  # 🔥 NEW
        )

        news_items.append(item)

    logger.info(f"Processed {len(news_items)} articles through the pipeline.")

    # --- Step 5: Sort ---
    news_items.sort(key=lambda x: x.urgency, reverse=True)

    logger.info("Pipeline completed successfully.")
    return news_items


def get_top_urgent(news_items: List[NewsItem], n: int = 5) -> List[NewsItem]:
    return news_items[:n]


def filter_by_category(news_items: List[NewsItem], category: str) -> List[NewsItem]:
    if category == "All":
        return news_items
    return [item for item in news_items if item.category == category]