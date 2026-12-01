
import streamlit as st
import pandas as pd
import yfinance as yf

from agents.swing_agent import analyze_swing
from agents.chief_analyst import chief_analysis

st.set_page_config(
    page_title="MarketIntel India",
    page_icon="📈",
    layout="wide"
)

st.title("📈 MarketIntel India")
st.subheader("AI Multi-Agent Stock Research System")

st.info("Version 1.1 | Technical & Swing Scanner")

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
                    progress=False,
                    auto_adjust=True
                )

                if df.empty:
                    continue

                close = df["Close"]

                if isinstance(close, pd.DataFrame):
                    close = close.iloc[:, 0]

                close = close.dropna()

                if len(close) < 100:
                    continue

                price = float(close.iloc[-1])

                ema9 = float(
                    close.ewm(span=9).mean().iloc[-1]
                )

                ema20 = float(
                    close.ewm(span=20).mean().iloc[-1]
                )

                ema100 = float(
                    close.ewm(span=100).mean().iloc[-1]
                )

                delta = close.diff()

                gain = delta.clip(lower=0).ewm(
                    alpha=1/14,
                    adjust=False
                ).mean()

                loss = (-delta.clip(upper=0)).ewm(
                    alpha=1/14,
                    adjust=False
                ).mean()

                rs = gain / loss.replace(0, float("nan"))

                rsi = float(
                    (100 - (100 / (1 + rs))).iloc[-1]
                )

                return_4m = (
                    (price / float(close.iloc[-84]) - 1) * 100
                )

                swing_data = {
                    "price": price,
                    "ema20": ema20,
                    "ema100": ema100,
                    "rsi": rsi,
                    "return_4m": return_4m
                }

                swing_report = analyze_swing(swing_data)

                trend = (
                    "Bullish"
                    if price > ema9 > ema20 > ema100
                    else "Watch"
                )

                results.append({
                    "Stock": name,
                    "Price": round(price, 2),
                    "EMA 9": round(ema9, 2),
                    "EMA 20": round(ema20, 2),
                    "EMA 100": round(ema100, 2),
                    "RSI": round(rsi, 2),
                    "4 Month Return %": round(return_4m, 2),
                    "Trend": trend,
                    "Swing Score": swing_report.get("score", 0),
                    "Swing Rating": swing_report.get("rating", "Unavailable")
                })

            except Exception as e:
                st.warning(f"{name}: Data unavailable")

    if results:

        result_df = pd.DataFrame(results)

        st.success("Analysis completed")

        st.dataframe(
            result_df,
            use_container_width=True
        )

        st.subheader("Chief Analyst Summary")

        for row in results:

            st.write("###", row["Stock"])

            report = chief_analysis({
                "swing": {
                    "rating": row["Swing Rating"],
                    "risks": []
                }
            })

            st.write("Swing Rating:", row["Swing Rating"])
            st.write("Overall Status:", report["final_status"])

    else:
        st.warning(
            "No stock data available. Try again later."
        )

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
