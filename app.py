import yfinance as yf
import pandas as pd
import streamlit as st
import requests
from datetime import datetime
import plotly.express as px

# ---------------- Page Config ----------------
st.set_page_config(page_title="Weather vs NIFTY 50", layout="wide")

st.title("📊 Weather vs NIFTY 50 Dashboard")
st.caption(
    "Exploratory analysis of Bangalore weather patterns vs NIFTY 50 market movements"
)

# ---------------- Load NIFTY Data ----------------
@st.cache_data
def load_nifty_data():
    ticker = "^NSEI"  # NIFTY 50 index
    data = yf.download(ticker, period="6mo", interval="1d")
    data = data.reset_index()
    return data

nifty_df = load_nifty_data()
# Flatten yfinance multi-index columns
if isinstance(nifty_df.columns, pd.MultiIndex):
    nifty_df.columns = [col[0] for col in nifty_df.columns]


st.subheader("NIFTY 50 – Last 6 Months")
st.dataframe(nifty_df.tail())

# ---------------- Load Weather Data ----------------
API_KEY = "f708ca69d67cd6d52c15b2807db7a3c6"
CITY = "Bangalore"

@st.cache_data
def load_weather_data():
    url = (
        "https://api.openweathermap.org/data/2.5/weather"
        f"?q={CITY}&units=metric&appid={API_KEY}"
    )
    response = requests.get(url)
    data = response.json()

    if response.status_code != 200:
        st.error(f"Weather API error: {data.get('message', 'Unknown error')}")
        return pd.DataFrame()

    weather_record = {
        "Date": datetime.fromtimestamp(data["dt"]).date(),
        "Temperature (°C)": data["main"]["temp"],
        "Humidity (%)": data["main"]["humidity"],
        "Weather": data["weather"][0]["description"],
    }

    return pd.DataFrame([weather_record])

weather_df = load_weather_data()

st.subheader("Bangalore Weather (Current)")
st.dataframe(weather_df)

# ---------------- NIFTY Data Preparation ----------------
nifty_df["Date"] = pd.to_datetime(nifty_df["Date"]).dt.date
nifty_df["Daily_Return (%)"] = nifty_df["Close"].pct_change() * 100

# ---------------- Merge Data ----------------
# ---------------- Merge Data ----------------
if not weather_df.empty:
    merged_df = pd.merge(
        nifty_df,
        weather_df,
        on="Date",
        how="inner"
    )

    st.subheader("Merged Weather & NIFTY Data")
    st.dataframe(merged_df)
else:
    merged_df = pd.DataFrame()
    st.warning("Weather data unavailable. Showing stock data only.")


# ---------------- Correlation ----------------
if not merged_df.empty:
    corr = merged_df["Daily_Return (%)"].corr(
        merged_df["Temperature (°C)"]
    )
    st.metric(
        "Correlation: NIFTY Daily Return vs Temperature",
        f"{corr:.4f}"
    )
else:
    st.warning("Not enough overlapping data for correlation analysis.")

# ---------------- Visualization ----------------
fig = px.line(
    nifty_df,
    x="Date",
    y="Close",
    title="NIFTY 50 Closing Price (Last 6 Months)",
)

st.plotly_chart(fig, use_container_width=True)
