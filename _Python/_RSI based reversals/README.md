# Trade Finder – Forex RSI Viewer

A Streamlit web app that fetches live Forex data from Yahoo Finance and displays price action together with the Relative Strength Index (RSI).  
Useful for quickly spotting potential consolidation zones and trend-reversal opportunities on multiple currency pairs and timeframes.

**Author:** Roman  
**Created:** 14 Jul 2025

---

## Features

- **Multi-pair support** – 27 major and cross currency pairs (EURUSD, GBPUSD, USDJPY, AUDUSD, etc.)
- **Flexible timeframes** – 5 min, 15 min, 1 hour, 1 day
- **Adjustable look-back period** – Automatically limited according to Yahoo Finance data availability rules
- **Price + RSI chart**
  - Close price with 5-period centered smoothing
  - RSI (14-period)
  - Overbought (70) and Oversold (30) reference lines
  - Visual markers when RSI < 25 (prepare for buy) or RSI > 75 (prepare for sell)
- **Dark theme** optimized for trading screens
- **Built-in educational notes** explaining RSI interpretation and common strategies
- **Data caching** (5-minute TTL) to reduce repeated Yahoo Finance calls

---

## Requirements

- Python 3.9+
- Packages listed in `requirements.txt` (recommended):

```bash
streamlit
pandas
yfinance
ta
matplotlib
numpy
```

Install with:

```bash
pip install streamlit pandas yfinance ta matplotlib numpy
```

---

## How to Run

```bash
streamlit run fxRSI.py --server.port 8501
```

Then open the browser at `http://localhost:8501`.

---

## Usage

1. Select a **Currency Pair** from the dropdown.
2. Choose a **Timeframe** (5 min / 15 min / 1 hour / 1 day).
3. Select the **Period** (look-back window).  
   Note: shorter intraday intervals (5m / 15m) are limited by Yahoo Finance to a maximum of 60 days.
4. The chart updates automatically. Expand the “Tool notes” and “RSI” sections for guidance.

**Tip for today’s signals:**  
Use `TF: 15 min` + `PERIOD: 2 days` to zoom in on recent price action.

---

## RSI Signal Logic (as implemented)

| Condition     | Marker Color | Meaning                     |
|---------------|--------------|-----------------------------|
| RSI < 25      | Green        | Prepare for potential buy   |
| RSI > 75      | Red          | Prepare for potential sell  |
| RSI > 70      | Red dashed   | Classic overbought zone     |
| RSI < 30      | Green dashed | Classic oversold zone       |

The app uses more aggressive thresholds (25 / 75) for the scatter markers than the traditional 30 / 70 levels.

---

## Technical Notes

- Data source: Yahoo Finance via `yfinance`
- Weekend data is filtered out (`weekday < 5`)
- RSI calculated with the `ta` library (`RSIIndicator`, window=14)
- Chart rendered with Matplotlib (dual-axis price + RSI)
- Streamlit caching (`@st.cache_data`) prevents unnecessary re-downloads when widgets are changed

---

## Limitations

- Yahoo Finance imposes strict limits on historical intraday data. 5-minute and 15-minute bars are only available for the last ~60 days.
- The tool is intended for visual analysis and educational purposes, **not** as an automated trading system.
- No position sizing, risk management, or order execution is included.

---

## License

Personal / educational use.
