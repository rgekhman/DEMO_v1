# streamlit run fxRSI.py --server.port 8501
#
# 7/14/25 - Roman
# Shows data from Yahoo Finance for a selected currency pair.
# Also shows RSI indicator, for observing price consolidation and trend reversals.
#
import streamlit as st
import pandas as pd
import yfinance as yf
import ta
import matplotlib.pyplot as plt
import numpy as np

# set_page_config MUST be the first Streamlit command in the script.
st.set_page_config(page_title="Trade Finder", layout="wide")


@st.cache_data(ttl=300, show_spinner="Fetching data from Yahoo Finance...")
def fetch_data(xpair, interval, period_days):
    """
    Fetch historical data for a given currency pair from Yahoo Finance.
    Cached for 5 minutes so switching between widgets on the same
    pair/interval/period doesn't trigger a fresh network call every time.
    """
    try:
        df = yf.download(xpair, period=period_days, interval=interval, progress=False)
    except Exception as e:
        st.error(f"Could not reach Yahoo Finance: {e}")
        st.stop()

    if df.empty:
        st.error("Failed to fetch data. Try another timeframe or check your connection.")
        st.stop()

    df = df[df.index.weekday < 5]
    df = df.rename(columns=str.title)
    df.index.name = "Date"

    return df


def plot_notes():
    with st.expander("⚙️ Tool notes"):
        st.write(
            """ This tool can reversal opportunities either on 1D, 1h, 15m or 5m.
                To zoom in on todays signals adjust TF:15 min PERIOD:2 days.
                 """
        )

    with st.expander("⚙️ RSI with Overbought/Oversold Zones"):
        st.write(
            """The Relative Strength Index (RSI) is a momentum oscillator
                 that measures the speed and change of price movements.
                 It's commonly used to identify overbought or oversold conditions in
                 financial markets — helping traders spot potential reversals or entry/exit points.
                 """
        )

    with st.expander("⚙️ RSI NOTES : "):
        st.markdown(
            """
            📈 How RSI Is Used in Trading:
            * &gt; 70	Overbought	-> Price may reverse downward
            * &lt; 30	Oversold	-> Price may reverse upward
            * ~50	Neutral (no clear momentum)	Often sideways movement"""
        )
        st.markdown(
            """
            📈 Common RSI Strategies:
            >Overbought/Oversold Reversal
            * Buy when RSI &lt; 30 and turns upward.
            * Sell when RSI &gt; 70 and turns downward.
            >Divergence
            * Bullish Divergence: price makes lower lows, but RSI makes higher lows -> Possible Upward Reversal.
            * Bearish Divergence: price makes higher highs, but RSI makes lower highs -> Possible Downward Reversal.
            >RSI with Trend
            * In an uptrend: RSI often stays between 40–90 (buy on dips to 40–50).
            * In a downtrend: RSI often stays between 10–60 (sell on rallies to 50–60). """
        )


def plot_price_rsi(df, _xpair, _tf, _period_days):
    """
    Plot the price and RSI on the same chart.
    """
    fig, ax1 = plt.subplots(figsize=(14, 8), facecolor="black")
    ax1.set_facecolor("#111111")

    df["Smooth"] = df["Close"].rolling(window=5, center=True).mean()

    # Price plot
    ax1.plot(df.index, df["Close"], label="Close Price", color="white", linewidth=1.5)
    ax1.plot(df.index, df["Smooth"], color="#05FDC8", alpha=0.5, label="Smoothed")
    ax1.set_ylabel("Price", color="white")
    ax1.tick_params(axis="y", labelcolor="white")
    ax1.tick_params(axis="x", labelcolor="white")
    ax1.grid(True, color="#333333")

    rsi = ta.momentum.RSIIndicator(df["Close"].squeeze(), window=14)
    df["RSI"] = rsi.rsi()
    df["Buy_Signal"] = df["RSI"] < 25
    df["Sell_Signal"] = df["RSI"] > 75

    # RSI plot
    ax2 = ax1.twinx()
    ax2.plot(df.index, df["RSI"], label="RSI", color="#7CEFF3", linewidth=0.1)
    ax2.axhline(70, color="#E22626", linestyle="--", label="Overbought", linewidth=1)
    ax2.axhline(30, color="#23F806", linestyle="--", label="Oversold", linewidth=1)
    ax2.scatter(
        df.index[df["Buy_Signal"]], df["RSI"][df["Buy_Signal"]],
        color="#00BB09", marker="o", label="Prepare for buy Signals",
    )
    ax2.scatter(
        df.index[df["Sell_Signal"]], df["RSI"][df["Sell_Signal"]],
        color="#F30101", marker="o", label="Prepare for Sell Signals",
    )

    ax2.set_ylabel("RSI", color="white")
    ax2.tick_params(axis="y", labelcolor="white")
    ax1.tick_params(axis="x", labelcolor="white")
    ax2.grid(True, color="#333333")
    fig.tight_layout()
    fig.text(
        0.5, 0.5, _xpair + "\n" + _tf + " : " + _period_days,
        fontsize=20, color="gray", ha="center", va="center", alpha=0.3, rotation=0,
    )
    st.pyplot(fig)


# --- Dark theme CSS ---
st.markdown(
    """
    <style>
        body {
            background-color: #111111;
            color: white;
        }
        .stApp {
            background-color: #111111;
        }

        /* Expander label text color */
        .streamlit-expanderHeader {
            color: white !important;
        }

        details > summary {
            color: white !important;
            font-weight: bold;
        }

        .st-emotion-cache-1r4qj8v {
            color: gray !important;
        }

        /* Force white text inside all expanders */
        [data-testid="stExpander"] .streamlit-expanderContent {
            color: white !important;
        }

        /* Optional: also make the expander header white */
        [data-testid="stExpander"] [role="button"] {
            color: white !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("Trade Finder")

ccyPairCol, tfCol, periodCol = st.columns(3)

pairs_map = {
    "EURUSD": "EURUSD=X", "GBPUSD": "GBPUSD=X", "USDJPY": "USDJPY=X",
    "AUDUSD": "AUDUSD=X", "NZDUSD": "NZDUSD=X", "USDCAD": "USDCAD=X",
    "USDCHF": "USDCHF=X", "EURCAD": "EURCAD=X", "EURAUD": "EURAUD=X",
    "EURNZD": "EURNZD=X", "EURGBP": "EURGBP=X", "EURJPY": "EURJPY=X",
    "EURCHF": "EURCHF=X", "AUDJPY": "AUDJPY=X", "AUDCHF": "AUDCHF=X",
    "NZDJPY": "NZDJPY=X", "NZDCHF": "NZDCHF=X", "AUDCAD": "AUDCAD=X",
    "AUDNZD": "AUDNZD=X", "GBPJPY": "GBPJPY=X", "GBPCHF": "GBPCHF=X",
    "GBPAUD": "GBPAUD=X", "GBPCAD": "GBPCAD=X", "GBPNZD": "GBPNZD=X",
    "CHFJPY": "CHFJPY=X", "CADJPY": "CADJPY=X", "CADCHF": "CADCHF=X",
}

with ccyPairCol:
    st.markdown("### Ccy Pair")
    selected_pair = st.selectbox("Currency Pair", list(pairs_map.keys()))

xpair = pairs_map[selected_pair]

timeframe_map = {"5 min": "5m", "15 min": "15m", "1 hour": "1h", "1 day": "1d"}

with tfCol:
    st.markdown("### Timeframe")
    selected_tf = st.selectbox("Select Timeframe", list(timeframe_map.keys()), index=2)

interval = timeframe_map[selected_tf]

timeframe_map_days = {
    "2 days": "2d", "5 days": "5d", "10 days": "10d",
    "30 days": "30d", "60 days": "60d", "120 days": "120d",
}

# Yahoo Finance rejects some interval/period combinations
# (e.g. 5m/15m data is only available for the last 60 days).
intraday_max_period = {"5m": "60d", "15m": "60d", "1h": "120d"}
if interval in intraday_max_period:
    max_days = int(intraday_max_period[interval].rstrip("d"))
    timeframe_map_days = {
        label: val for label, val in timeframe_map_days.items()
        if int(val.rstrip("d")) <= max_days
    }

with periodCol:
    st.markdown("### Period")
    selected_tf_days = st.selectbox(
        "Select Days", list(timeframe_map_days.keys()),
        index=min(3, len(timeframe_map_days) - 1),
    )

period_days = timeframe_map_days[selected_tf_days]

# --- Fetch Data ---
dfData = fetch_data(xpair, interval, period_days)

# --- Plot Price + RSI ---
plot_price_rsi(dfData, xpair, interval, period_days)

plot_notes()
