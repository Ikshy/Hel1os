# =============================================================================
# app/config.py
# Purpose: Central configuration file for the HELIOS system.
#          All constants, settings, and environment variables are loaded here.
#          This keeps config changes in ONE place — no hunting through files.
# =============================================================================

import os
from dotenv import load_dotenv

# Load variables from the .env file into the environment
load_dotenv()


class Config:
    """
    All configuration values for HELIOS.
    Access them as: Config.NEWS_API_KEY, Config.ARTICLE_COUNT, etc.
    """

    # --- API Settings ---
    NEWS_API_KEY: str = os.getenv("NEWS_API_KEY", "")
    NEWS_API_BASE_URL: str = "https://newsapi.org/v2/top-headlines"

    # --- Article Settings ---
    ARTICLE_COUNT: int = int(os.getenv("ARTICLE_COUNT", 30))
    # These are the categories NewsAPI supports for top-headlines
    NEWS_SOURCES: list = [
        "bbc-news",
        "cnn",
        "al-jazeera-english",
        "reuters",
        "the-guardian-uk",
    ]

    # --- Logging ---
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE: str = "logs/app.log"

    # --- App Display ---
    APP_TITLE: str = "HELIOS"
    APP_SUBTITLE: str = "Real-Time Crisis Intelligence System"
    TOP_N_URGENT: int = 5  # How many top urgent news items to highlight

    # --- Crisis categories the system can detect ---
    CATEGORIES: list = ["Disaster", "Conflict", "Economy", "Health", "Other"]
