# 🛰️ HELIOS — Real-Time Crisis Intelligence System 
> **Scan the planet. Surface what matters.**

[![Python](https://img.shields.io/badge/Python-3.9+-blue?style=flat-square&logo=python)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.32-red?style=flat-square&logo=streamlit)](https://streamlit.io)
[![NewsAPI](https://img.shields.io/badge/Data-NewsAPI-orange?style=flat-square)](https://newsapi.org)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

---

## 📌 Project Overview

**HELIOS** (Headline Event & Location Intelligence Operations System) is a real-time crisis intelligence dashboard built in Python and Streamlit. It fetches live news headlines from around the world, classifies them into crisis categories, scores them by urgency, and displays the most critical stories in a clean, dark-themed command dashboard.

This is the **Lite Version** — designed to be clean, understandable, and extensible. It uses keyword-based classification and scoring so anyone can understand exactly how it works, with clear extension points for ML models in the future.

---

## 🌍 Problem Statement

In a world with thousands of news sources publishing every minute, emergency responders, journalists, NGOs, and analysts face a critical challenge:

> **How do you quickly identify what truly matters from an ocean of noise?**

A local fire in one region is routine. A hurricane displacing 200,000 people is a crisis. A currency collapse triggering mass unemployment is an economic disaster. Without intelligent filtering, these critical events can be buried under celebrity news and sports scores.

---

## 💡 Solution

HELIOS solves this by:

1. **Fetching** live crisis-relevant news using the NewsAPI
2. **Classifying** each article into one of 5 categories: Disaster, Conflict, Economy, Health, or Other
3. **Scoring** each article with an urgency score (0–100) based on crisis-signaling keywords
4. **Displaying** everything in a dark-themed intelligence dashboard, surfacing the top 5 most urgent stories first

---

## ✨ Features

| Feature | Description |
|---|---|
| 🔄 **Live News Feed** | Fetches real-time headlines filtered for crisis-relevant content |
| 🏷️ **Auto Classification** | 5-category keyword classifier (Disaster / Conflict / Economy / Health / Other) |
| 🔥 **Urgency Scoring** | Weighted keyword scoring system (0–100) |
| 🚨 **Top 5 Critical Alerts** | Always surfaces the 5 most urgent stories prominently |
| 📊 **Category Donut Chart** | Visual breakdown of crisis type distribution |
| 📉 **Urgency Histogram** | Distribution of urgency scores across all fetched articles |
| 🔍 **Category Filter** | Filter the full article list by crisis type |
| 📋 **Sortable Data Table** | Full article list with score progress bar |
| 🌑 **Dark Command UI** | High-contrast dashboard built for readability under pressure |
| 📝 **File Logging** | All events logged to `logs/app.log` for debugging |
| 🔌 **ML Extension Points** | Clean hooks to plug in a trained scikit-learn model later |

---

## 🧱 Tech Stack

| Layer | Technology |
|---|---|
| **Language** | Python 3.9+ |
| **Dashboard** | Streamlit 1.32 |
| **Data Source** | NewsAPI (`/v2/everything`) |
| **HTTP Client** | `requests` |
| **Charts** | Plotly Express / Graph Objects |
| **Data** | Pandas DataFrames |
| **Config** | `python-dotenv` (.env file) |
| **Future ML** | scikit-learn (placeholder included) |

---

## 📁 Project Structure

```
helios-lite/
│
├── app/
│   ├── main.py          # Streamlit dashboard (UI only)
│   └── config.py        # All config constants & env loading
│
├── data/
│   └── fetch_news.py    # NewsAPI data fetching & parsing
│
├── processing/
│   ├── classifier.py    # Keyword-based crisis category classifier
│   └── urgency.py       # Urgency score calculator
│
├── core/
│   └── pipeline.py      # Orchestration: fetch → classify → score → sort
│
├── services/
│   └── news_service.py  # Business logic layer (used by UI)
│
├── schemas/
│   └── news_schema.py   # NewsItem dataclass (the core data model)
│
├── utils/
│   └── helpers.py       # Shared utility functions (logger, formatting)
│
├── models/
│   └── model_placeholder.txt  # Reserved for future ML model (.pkl)
│
├── logs/
│   └── app.log          # Runtime logs
│
├── assets/
│   └── screenshots/     # Dashboard screenshots 
│
├── .env                 # API key (not committed to git)
├── requirements.txt     # Python dependencies
├── run.py               # Convenience launcher: python run.py
└── README.md            # This file
```

---

## 🚀 Demo Instructions

### Prerequisites

- Python 3.9 or higher
- A free NewsAPI key ([Register here](https://newsapi.org/register) — takes 30 seconds)

### Step 1: Clone or Download the Project

```bash
git clone https://github.com/yourname/helios-lite.git
cd helios-lite
```

### Step 2: Create a Virtual Environment (Recommended)

```bash
python -m venv venv

# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Your API Key

Open the `.env` file and replace the placeholder with your real key:

```env
NEWS_API_KEY=abc123yourkeyhere
ARTICLE_COUNT=30
LOG_LEVEL=INFO
```

### Step 5: Launch HELIOS

**Option A — Using the launcher (recommended):**
```bash
python run.py
```

**Option B — Direct Streamlit command:**
```bash
streamlit run app/main.py
```

The dashboard will automatically open at `http://localhost:8501` in your browser.

---

## 📸 Screenshots

> Add your screenshots to `assets/screenshots/` after launching the dashboard.

| Dashboard View | Category Filter |
|---|---|
| *(Add screenshot here)* | *(Add screenshot here)* |

---

## 🔬 How It Works

### Classification

Every article goes through `processing/classifier.py`. The text (title + description) is lowercased and scanned against keyword dictionaries for each crisis category. The first matching category wins:

```
"earthquake struck killing dozens" → Disaster (matched: "earthquake", "killing")
"central bank raises interest rates" → Economy (matched: "interest rate")
"troops advance on northern border" → Conflict (matched: "troops")
```

### Urgency Scoring

Every article is also scored by `processing/urgency.py`. Each keyword found adds its weight to the score, which is capped at 100:

```
"nuclear plant explosion" → nuclear(35) + explosion(22) = 57 → 🟠 HIGH
"deadly earthquake tsunami" → deadly(15) + earthquake(25) + tsunami(25) = 65 → 🟠 HIGH  
"mass casualty attack nuclear" → mass casualty(35) + attack(22) + nuclear(35) = 92 → 🔴 CRITICAL
```

---

## 🔮 Future Improvements

| Improvement | Priority | Effort |
|---|---|---|
| 🤖 Train a TF-IDF + LogisticRegression classifier on AG News | High | Medium |
| 🗺️ Add a geographic heatmap of crisis locations | High | High |
| 💬 Add real sentiment analysis (VADER or TextBlob) | Medium | Low |
| 📱 Deploy to Streamlit Cloud for public access | Medium | Low |
| 🔔 Add alerting system (email/Telegram for CRITICAL events) | Medium | Medium |
| 📡 Add RSS feed support (no API key required) | Low | Medium |
| 🗄️ Add SQLite storage to track crisis trends over time | Low | High |
| 🔁 Add auto-refresh every N minutes | Low | Low |

---

## ⚠️ Limitations

- **NewsAPI Free Tier**: Limited to 100 requests/day and articles up to 1 month old. The dashboard caches data for 5 minutes to reduce API calls.
- **Keyword Classifier**: Accuracy is lower than ML models. False positives (e.g., "stock market crash" classified as Conflict due to "attack") may occur occasionally.
- **No Real-Time Streaming**: Data is fetched on demand (with 5-min cache), not pushed in real time.

---

## 📄 License

MIT License — free to use, modify, and distribute.

---

## 🙌 Acknowledgements

- [NewsAPI](https://newsapi.org) for the data feed
- [Streamlit](https://streamlit.io) for making Python dashboards effortless
- [Plotly](https://plotly.com) for interactive charts

---

*Built as a demonstration of clean Python architecture principles — modular, readable, and production-style.*
