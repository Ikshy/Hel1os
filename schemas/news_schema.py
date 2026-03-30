from dataclasses import dataclass, field
from typing import Optional


@dataclass
class NewsItem:
  


    title: str
    description: str
    url: str
    source: str
    published: str
    category: str = "Other"
    urgency: int = 0
    sentiment: Optional[str] = None

    #  NEW FIELD (MAP SUPPORT)
    location: Optional[str] = None

    def to_dict(self) -> dict:
        return {
            "Title": self.title,
            "Source": self.source,
            "Category": self.category,
            "Urgency": self.urgency,
            "Sentiment": self.sentiment or "N/A",
            "Published": self.published,
            "Location": self.location or "Unknown",  # 🔥 NEW
            "URL": self.url,
        }