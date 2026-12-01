
import streamlit as st
import pandas as pd
import yfinance as yf

st.set_page_config(
    page_title="MarketIntel India",
    page_icon="📈",
    layout="wide"
)

st.title("📈 MarketIntel India")
st.subheader("AI Multi-Agent Stock Research System")

st.info("Version 1.0 | Initial Stock Scanner")

stocks = {
    "Reliance": "RELIANCE.NS",
    "HDFC Bank": "HDFCBANK.NS",
    "ICICI Bank": "ICICIBANK.NS",
    "TCS": "TCS.NS",
    "Infosys": "INFY.NS",
    "Tata Motors": "TMPV.NS",
    "ITC": "ITC.NS",
    "SBI": "SBIN.NS"
}

st.sidebar.header("Stock Scanner")
selected = st.sidebar.multiselect(
    "Select Stocks",
    list(stocks.keys()),
    default=list(stocks.keys())
)

if st.button("Run Stock Scanner"):
    results = []

    with st.spinner("Analyzing stocks..."):
        for name in selected:
            try:
                df = yf.download(
                    stocks[name],
                    period="6mo",
                    interval="1d",
                    progress=False
                )

                if df.empty:
                    continue

                close = df["Close"]
                if isinstance(close, pd.DataFrame):
                    close = close.iloc[:, 0]

                ema9 = close.ewm(span=9).mean().iloc[-1]
                ema20 = close.ewm(span=20).mean().iloc[-1]
                ema100 = close.ewm(span=100).mean().iloc[-1]
                price = close.iloc[-1]

                delta = close.diff()
                gain = delta.clip(lower=0).ewm(
                    alpha=1/14, adjust=False
                ).mean()
                loss = (-delta.clip(upper=0)).ewm(
                    alpha=1/14, adjust=False
                ).mean()

                rs = gain / loss.replace(0, float("nan"))
                rsi = (100 - (100 / (1 + rs))).iloc[-1]

                trend = (
                    "Bullish"
                    if price > ema9 > ema20 > ema100
                    else "Watch"
                )

                results.append({
                    "Stock": name,
                    "Price": round(float(price), 2),
                    "EMA 9": round(float(ema9), 2),
                    "EMA 20": round(float(ema20), 2),
                    "EMA 100": round(float(ema100), 2),
                    "RSI": round(float(rsi), 2),
                    "Trend": trend
                })

            except Exception as e:
                st.warning(f"{name}: Data unavailable")

    if results:
        result_df = pd.DataFrame(results)
        st.success("Analysis completed")
        st.dataframe(result_df, use_container_width=True)
    else:
        st.warning("No stock data available. Try again later.")

st.divider()

st.subheader("Our AI Agents")

agents = [
    "Global Market & News",
    "Company Results",
    "Fundamental Analysis",
    "Bulk Deal Intelligence",
    "Block Deal Intelligence",
    "FII / DII Intelligence",
    "Intraday Scanner",
    "Swing Trading Scanner",
    "Chief AI Analyst"
]

for agent in agents:
    st.write("🔹", agent)

st.caption(
    "Research prototype. Market data may be delayed or unavailable. "
    "Not a trading recommendation."
)
