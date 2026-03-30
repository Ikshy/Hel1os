from __future__ import annotations

from pathlib import Path

from joblib import dump
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

MODEL_PATH = Path("models/classifier_model.joblib")


def build_training_data():
    return [
        # Disaster
        ("earthquake destroys city", "Disaster"),
        ("flood warning issued", "Disaster"),
        ("wildfire spreads rapidly", "Disaster"),
        ("cyclone hits coastal area", "Disaster"),
        ("tsunami alert after quake", "Disaster"),

        # Conflict
        ("war begins after attack", "Conflict"),
        ("military launches missile", "Conflict"),
        ("terrorist explosion kills many", "Conflict"),
        ("armed conflict escalates", "Conflict"),
        ("protest turns violent", "Conflict"),

        # Economy
        ("stock market crash today", "Economy"),
        ("inflation rises sharply", "Economy"),
        ("economic recession expected", "Economy"),
        ("bank collapse triggers crisis", "Economy"),
        ("oil prices increase globally", "Economy"),

        # Health
        ("virus outbreak spreads", "Health"),
        ("pandemic emergency declared", "Health"),
        ("hospital reports infection surge", "Health"),
        ("new disease discovered", "Health"),
        ("epidemic spreads rapidly", "Health"),

        # Other
        ("football match held", "Other"),
        ("new movie released", "Other"),
        ("technology conference opens", "Other"),
        ("celebrity wins award", "Other"),
    ]


def train_and_save_model() -> None:
    data = build_training_data()
    texts = [item[0] for item in data]
    labels = [item[1] for item in data]

    model = Pipeline([
        ("tfidf", TfidfVectorizer(ngram_range=(1, 2), stop_words="english")),
        ("clf", LogisticRegression(max_iter=1000)),
    ])

    model.fit(texts, labels)

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    dump(model, MODEL_PATH)
    print(f"Saved model to {MODEL_PATH}")


if __name__ == "__main__":
    train_and_save_model()