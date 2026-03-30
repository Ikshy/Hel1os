import logging
import os
import re
from datetime import datetime, timezone
from logging.handlers import RotatingFileHandler

from app.config import Config


def setup_logger(name: str) -> logging.Logger:
    logger = logging.getLogger(name)
    if logger.handlers:
        return logger

    logger.setLevel(Config.LOG_LEVEL)

    formatter = logging.Formatter(
        fmt="[%(asctime)s] %(levelname)s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    log_file = Config.LOG_FILE
    log_dir = os.path.dirname(log_file)
    if log_dir:
        os.makedirs(log_dir, exist_ok=True)

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    file_handler = RotatingFileHandler(
        log_file,
        maxBytes=1_000_000,
        backupCount=3,
        encoding="utf-8",
    )
    file_handler.setFormatter(formatter)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)
    logger.propagate = False
    return logger


def clean_text(text: str) -> str:
    if not text:
        return ""
    text = text.replace("\n", " ").replace("\r", " ")
    text = re.sub(r"\s+", " ", text)
    return text.strip().lower()


def format_published_date(raw_date: str) -> str:
    if not raw_date:
        return "Unknown"

    try:
        value = raw_date.strip()
        if value.endswith("Z"):
            value = value.replace("Z", "+00:00")
        dt = datetime.fromisoformat(value)
        if dt.tzinfo is not None:
            dt = dt.astimezone(timezone.utc).replace(tzinfo=None)
        return dt.strftime("%b %d, %Y %H:%M")
    except Exception:
        return raw_date


def urgency_badge(score: int) -> str:
    if score >= 80:
        return "🔴 CRITICAL"
    if score >= 55:
        return "🟠 HIGH"
    if score >= 30:
        return "🟡 MODERATE"
    return "🟢 LOW"


def category_icon(category: str) -> str:
    icons = {
        "Disaster": "🌪️",
        "Conflict": "⚔️",
        "Economy": "📉",
        "Health": "🏥",
        "Other": "📰",
    }
    return icons.get(category, "📰")