from __future__ import annotations

import streamlit as st
import plotly.express as px
import pandas as pd
import time

from app.config import Config
from services.news_service import NewsService

# PAGE CONFIG
st.set_page_config(page_title="HELIOS", page_icon="🌍", layout="wide")

st.title(" HELIOS - Crisis Intelligence System")

# 🔥 AUTO REFRESH (EVERY 10 MIN)
REFRESH_INTERVAL = 600  # seconds
if "last_refresh" not in st.session_state:
    st.session_state.last_refresh = time.time()

if time.time() - st.session_state.last_refresh > REFRESH_INTERVAL:
    st.session_state.last_refresh = time.time()
    st.rerun()

# SIDEBAR
st.sidebar.header("Controls")

if st.sidebar.button(" Manual Refresh"):
    st.cache_data.clear()
    st.rerun()

selected_category = st.sidebar.selectbox(
    "Filter by Category",
    ["All"] + Config.CATEGORIES
)

article_count = st.sidebar.slider(
    "Number of Articles",
    10, 50, Config.ARTICLE_COUNT
)

# LOAD DATA
@st.cache_data(ttl=300)
def load_data(count):
    service = NewsService()
    return service.get_all_news(article_count=count)

news_items = load_data(article_count)

if not news_items:
    st.error("No news found")
    st.stop()

service = NewsService()

# FILTER
if selected_category != "All":
    news_items = service.get_filtered_news(news_items, selected_category)

# STATS
stats = service.get_stats(news_items)

col1, col2, col3 = st.columns(3)

col1.metric("Total News", stats["total"])
col2.metric("Critical", stats["critical"])
col3.metric("Avg Urgency", stats["avg_urgency"])

# CHART
category_data = service.get_category_summary(news_items)

fig = px.pie(
    names=list(category_data.keys()),
    values=list(category_data.values()),
    title="Category Distribution"
)

st.plotly_chart(fig, use_container_width=True)

# 🔥 MAP
location_coords = {
    "USA": [37.0902, -95.7129],
    "India": [20.5937, 78.9629],
    "China": [35.8617, 104.1954],
    "Russia": [61.5240, 105.3188],
    "Ukraine": [48.3794, 31.1656],
    "Bangladesh": [23.6850, 90.3563],
}

map_data = []

for item in news_items:
    if item.location in location_coords:
        coords = location_coords[item.location]
        map_data.append({"lat": coords[0], "lon": coords[1]})

if map_data:
    df = pd.DataFrame(map_data)
    st.subheader(" Crisis Locations")
    st.map(df)

# NEWS LIST
st.subheader(" Live Crisis Feed")

for item in news_items:
    if item.urgency >= 80:
        st.error(f"{item.title} ({item.urgency})")
    elif item.urgency >= 50:
        st.warning(f"{item.title} ({item.urgency})")
    else:
        st.success(f"{item.title} ({item.urgency})")

    st.caption(f"{item.source} | {item.published}")
    st.markdown(f"[Read more]({item.url})")
    st.markdown("---")