from __future__ import annotations

from pathlib import Path
from typing import Dict, List, Optional

from joblib import load

from utils.helpers import clean_text, setup_logger

#  NEW IMPORT
from transformers import pipeline

logger = setup_logger(__name__)

MODEL_PATH = Path("models/classifier_model.joblib")

#  LOAD HF MODEL (LOAD ONCE)
try:
    hf_classifier = pipeline("zero-shot-classification")
    HF_AVAILABLE = True
    logger.info("HuggingFace classifier loaded")
except Exception as e:
    HF_AVAILABLE = False
    logger.warning(f"HuggingFace model not available: {e}")

HF_LABELS = ["Disaster", "Conflict", "Health", "Economy", "Other"]

CATEGORY_KEYWORDS: Dict[str, List[str]] = {
    "Disaster": [
        "earthquake", "flood", "hurricane", "tornado", "tsunami",
        "wildfire", "volcano", "landslide", "storm", "cyclone",
        "disaster", "catastrophe", "devastation", "famine", "drought",
        "evacuation", "rescue", "casualties", "destruction", "collapse",
    ],
    "Conflict": [
        "war", "attack", "strike", "military", "troops", "bomb",
        "explosion", "missile", "terrorist", "terrorism", "shooting",
        "conflict", "battle", "invasion", "siege", "hostage",
        "rebel", "coup", "assassination", "violence", "gunfire",
        "protest", "riot", "clashes", "armed",
    ],
    "Economy": [
        "recession", "inflation", "economy", "stock", "market crash",
        "gdp", "unemployment", "debt", "bankruptcy", "financial crisis",
        "sanctions", "trade war", "tariff", "interest rate", "federal reserve",
        "currency", "oil price", "energy crisis", "supply chain",
    ],
    "Health": [
        "pandemic", "epidemic", "outbreak", "virus", "covid",
        "disease", "infection", "vaccination", "health crisis",
        "hospital", "death toll", "quarantine", "mutation",
        "pathogen", "plague", "ebola", "mpox",
    ],
}

CATEGORY_PRIORITY = ["Disaster", "Conflict", "Health", "Economy", "Other"]

# -------------------------
# 🔥 NEW: HUGGINGFACE LAYER
# -------------------------
def _predict_with_hf(text: str) -> Optional[str]:
    if not HF_AVAILABLE:
        return None

    try:
        result = hf_classifier(text, HF_LABELS)
        label = result["labels"][0]

        logger.debug(f"HF prediction: {label}")
        return label
    except Exception as e:
        logger.warning(f"HF failed: {e}")
        return None


# -------------------------
# EXISTING ML MODEL
# -------------------------
def _predict_with_model(text: str) -> Optional[str]:
    if not MODEL_PATH.exists():
        return None

    try:
        model = load(MODEL_PATH)
        prediction = model.predict([text])[0]
        prediction = str(prediction).strip()
        return prediction if prediction in CATEGORY_KEYWORDS or prediction == "Other" else None
    except Exception as exc:
        logger.warning(f"ML model unavailable, falling back to rules: {exc}")
        return None


# -------------------------
# KEYWORD FALLBACK
# -------------------------
def _keyword_score(text: str) -> Dict[str, int]:
    scores: Dict[str, int] = {category: 0 for category in CATEGORY_KEYWORDS}
    for category, keywords in CATEGORY_KEYWORDS.items():
        for keyword in keywords:
            if keyword in text:
                scores[category] += 1
    return scores


# -------------------------
# 🔥 FINAL CLASSIFIER (MAIN)
# -------------------------
def classify_article(title: str, description: str) -> str:
    text = clean_text(f"{title} {description}")

    # 1️⃣ HuggingFace (BEST)
    hf_prediction = _predict_with_hf(text)
    if hf_prediction:
        return hf_prediction

    # 2️⃣ Local ML Model
    model_prediction = _predict_with_model(text)
    if model_prediction:
        return model_prediction

    # 3️⃣ Keyword fallback
    scores = _keyword_score(text)
    best_category = "Other"
    best_score = 0

    for category in CATEGORY_PRIORITY:
        score = scores.get(category, 0)
        if score > best_score:
            best_category = category
            best_score = score

    if best_score == 0:
        return "Other"

    logger.debug(f"Keyword classified as '{best_category}' with score {best_score}")
    return best_category