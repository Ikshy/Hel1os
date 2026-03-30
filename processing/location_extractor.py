import re
from typing import Optional
from utils.helpers import setup_logger

logger = setup_logger(__name__)

# 🔥 Advanced country pattern (extendable)
COUNTRY_PATTERNS = [
    r"\bUnited States\b|\bUSA\b|\bUS\b",
    r"\bIndia\b",
    r"\bChina\b",
    r"\bRussia\b",
    r"\bUkraine\b",
    r"\bBangladesh\b",
    r"\bGermany\b",
    r"\bFrance\b",
    r"\bUK\b|\bUnited Kingdom\b",
    r"\bJapan\b",
    r"\bIsrael\b",
    r"\bPalestine\b",
]


def extract_location(text: str) -> Optional[str]:
    """
    Extracts probable country/location from news text using regex patterns.
    Designed to be extendable toward NER (spaCy) later.
    """

    if not text:
        return None

    for pattern in COUNTRY_PATTERNS:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            location = match.group(0)
            logger.debug(f"Location detected: {location}")
            return location

    return None