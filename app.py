import streamlit as st
import pandas as pd

st.set_page_config(page_title="AKBB Swing Scanner", page_icon="📊", layout="wide")

st.title("📊 AKBB Swing Scanner")
st.caption("Educational demo • Sample data only • Not live NSE prices or trading signals")

# Illustrative rows only; values are deliberately labeled as demo data.
data = [
    {"Symbol":"COROMANDEL","Price":2028.30,"EMA20":1943.87,"EMA50":1908.20,"EMA200":1810.50,
     "RSI14":63.39,"RSI9":66.72,"MACD":34.97,"Signal":34.74,"Volume":270700,"AvgVol20":245000,"High20":2055.00},
    {"Symbol":"APOLLOTYRE","Price":485.20,"EMA20":472.10,"EMA50":461.80,"EMA200":438.00,
     "RSI14":57.20,"RSI9":59.10,"MACD":4.20,"Signal":3.60,"Volume":1850000,"AvgVol20":1500000,"High20":493.00},
    {"Symbol":"RKFORGE","Price":812.40,"EMA20":790.00,"EMA50":775.00,"EMA200":720.00,
     "RSI14":54.80,"RSI9":56.20,"MACD":8.10,"Signal":7.90,"Volume":420000,"AvgVol20":500000,"High20":840.00},
    {"Symbol":"DEMOIND","Price":320.00,"EMA20":325.00,"EMA50":318.00,"EMA200":300.00,
     "RSI14":48.00,"RSI9":46.50,"MACD":-1.20,"Signal":0.30,"Volume":800000,"AvgVol20":600000,"High20":350.00},
    {"Symbol":"SAMPLECO","Price":1260.00,"EMA20":1210.00,"EMA50":1180.00,"EMA200":1100.00,
     "RSI14":61.00,"RSI9":62.00,"MACD":15.00,"Signal":13.00,"Volume":900000,"AvgVol20":700000,"High20":1280.00},
]
df = pd.DataFrame(data)
df["Volume Ratio"] = (df["Volume"] / df["AvgVol20"]).round(2)
df["Distance from 20D High %"] = ((df["High20"] - df["Price"]) / df["High20"] * 100).round(2)

with st.sidebar:
    st.header("Stock Filters")
    min_rsi, max_rsi = st.slider("RSI 14 range", 0, 100, (50, 65))
    near_high = st.slider("Maximum distance from 20-day high (%)", 1, 10, 3)
    volume_only = st.checkbox("Volume above 20-day average", value=True)
    bullish_macd = st.checkbox("MACD above Signal", value=True)
    ema_trend = st.checkbox("Price > EMA20 > EMA50", value=True)
    show_all = st.checkbox("Show all sample stocks", value=False)

filtered = df.copy()
if not show_all:
    filtered = filtered[(filtered["RSI14"] >= min_rsi) & (filtered["RSI14"] <= max_rsi)]
    filtered = filtered[filtered["Distance from 20D High %"] <= near_high]
    if volume_only:
        filtered = filtered[filtered["Volume"] > filtered["AvgVol20"]]
    if bullish_macd:
        filtered = filtered[filtered["MACD"] > filtered["Signal"]]
    if ema_trend:
        filtered = filtered[(filtered["Price"] > filtered["EMA20"]) & (filtered["EMA20"] > filtered["EMA50"])]

m1, m2, m3 = st.columns(3)
m1.metric("Sample stocks", len(df))
m2.metric("Stocks matching filters", len(filtered))
m3.metric("Data mode", "DEMO")

st.subheader("Filtered stock list")
if filtered.empty:
    st.info("No sample stock matches these filters. Try widening the filters.")
else:
    view = filtered[["Symbol","Price","EMA20","EMA50","EMA200","RSI14","RSI9","MACD","Signal","Volume Ratio","Distance from 20D High %"]]
    st.dataframe(view, use_container_width=True, hide_index=True)

with st.expander("How to read these filters"):
    st.markdown("""
    - **EMA trend:** price is above EMA 20, and EMA 20 is above EMA 50.
    - **RSI 14:** filters stocks by the selected momentum range.
    - **MACD:** MACD line is above its signal line.
    - **Volume:** current sample volume is greater than the 20-day average.
    - **Near 20-day high:** price is within the selected percentage below the 20-day high.

    These are screening conditions for learning and paper-practice only. They do not predict future prices.
    """)

st.warning("Important: All rows and prices are fictional/sample demonstration data. This app is not connected to Dhan, NSE, or live market feeds. Do not use it to make real-money decisions.")
st.caption("Next development step for a live-data version: connect an authorized market-data API securely. Never paste API keys or passwords into this chat.")
