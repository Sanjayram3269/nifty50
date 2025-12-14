# Weather vs NIFTY 50 Dashboard

An exploratory data dashboard that combines Bangalore weather data with NIFTY 50 market movements to demonstrate cross-domain data analysis and visualization.

## Project Overview
This project explores how unrelated datasets—financial markets and weather—can be woven together for exploratory analysis. The goal is not prediction, but honest data storytelling.

## Features
- Fetches NIFTY 50 stock data (last 6 months) using yfinance
- Fetches current Bangalore weather data using OpenWeather API
- Handles real-world data constraints (non-trading days, API delays)
- Merges datasets by date when overlap exists
- Computes exploratory correlation without overstating causality
- Interactive visualization using Plotly and Streamlit

## Tech Stack
- Python
- Streamlit
- Pandas
- Plotly
- yfinance
- OpenWeather API

## How to Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
