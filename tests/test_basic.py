import unittest

from data.fetch_news import parse_raw_articles
from processing.classifier import classify_article
from processing.urgency import calculate_urgency
from schemas.news_schema import NewsItem


class TestHeliosCore(unittest.TestCase):
    def test_classify_disaster(self):
        result = classify_article("Major earthquake hits city", "Thousands evacuated after the quake")
        self.assertEqual(result, "Disaster")

    def test_classify_health(self):
        result = classify_article("New virus outbreak spreads", "Hospital admission rises")
        self.assertEqual(result, "Health")

    def test_urgency_is_capped(self):
        score = calculate_urgency(
            "nuclear catastrophe dead dead dead dead dead",
            "mass casualty thousands dead urgent breaking emergency"
        )
        self.assertLessEqual(score, 100)

    def test_parse_raw_articles_filters_removed(self):
        raw = [
            {"title": "[Removed]", "description": "x", "url": "u1", "source": {"name": "A"}, "publishedAt": "2024-01-01T00:00:00Z"},
            {"title": "Valid title", "description": None, "url": "u2", "source": {"name": "B"}, "publishedAt": "2024-01-01T00:00:00Z"},
            {"title": "Valid title", "description": None, "url": "u2", "source": {"name": "B"}, "publishedAt": "2024-01-01T00:00:00Z"},
        ]
        parsed = parse_raw_articles(raw)
        self.assertEqual(len(parsed), 1)

    def test_news_item_to_dict(self):
        item = NewsItem(
            title="Title",
            description="Desc",
            url="https://example.com",
            source="Source",
            published="Jan 01, 2024 10:00",
        )
        data = item.to_dict()
        self.assertEqual(data["Title"], "Title")
        self.assertEqual(data["Sentiment"], "N/A")


if __name__ == "__main__":
    unittest.main()