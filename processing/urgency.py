from __future__ import annotations

import re
from typing import Dict

from utils.helpers import clean_text, setup_logger

logger = setup_logger(__name__)

URGENCY_KEYWORDS: Dict[str, int] = {
    "nuclear": 35,
    "mass casualty": 35,
    "thousands dead": 35,
    "hundreds dead": 30,
    "catastrophic": 30,
    "genocide": 35,
    "earthquake": 25,
    "tsunami": 25,
    "hurricane": 25,
    "explosion": 22,
    "attack": 22,
    "missile": 22,
    "invasion": 25,
    "pandemic": 25,
    "outbreak": 22,
    "famine": 22,
    "flood": 20,
    "wildfire": 20,
    "war": 20,
    "coup": 22,
    "assassination": 22,
    "hostage": 20,
    "crisis": 15,
    "emergency": 15,
    "deadly": 15,
    "killed": 14,
    "dead": 12,
    "casualties": 14,
    "troops": 12,
    "military": 10,
    "conflict": 12,
    "collapse": 15,
    "recession": 12,
    "crash": 12,
    "riot": 10,
    "volcano": 12,
    "drought": 10,
    "epidemic": 15,
    "protest": 7,
    "strike": 6,
    "sanctions": 8,
    "tension": 6,
    "alert": 5,
    "warning": 5,
    "disruption": 5,
    "inflation": 6,
    "supply chain": 5,
}

CASUALTY_PATTERN = re.compile(r"\b\d{2,4}\s+(dead|killed|injured|wounded)\b", re.IGNORECASE)
MASS_CASUALTY_PATTERN = re.compile(r"\b(thousands|hundreds)\s+dead\b", re.IGNORECASE)


def calculate_urgency(title: str, description: str) -> int:
    combined_text = clean_text(f"{title} {description}")
    total_score = 0

    for keyword, weight in URGENCY_KEYWORDS.items():
        occurrences = combined_text.count(keyword)
        if occurrences:
            total_score += weight * occurrences
            logger.debug(f"Urgency +{weight * occurrences} for keyword: '{keyword}'")

    if CASUALTY_PATTERN.search(combined_text):
        total_score += 15
    if MASS_CASUALTY_PATTERN.search(combined_text):
        total_score += 20

    if "breaking" in combined_text:
        total_score += 5
    if "urgent" in combined_text:
        total_score += 10

    return min(total_score, 100)