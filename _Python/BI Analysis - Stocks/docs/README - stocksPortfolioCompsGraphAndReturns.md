# stocksPortfolioCompsGraphAndReturns.py

Plots normalized relative price performance for a set of tickers (an equal-weight portfolio comparison chart) and computes year-to-date and annualized portfolio returns.

### What it does

1. Resolves the ticker list either from `--tickers` or, if omitted, from an input CSV (`_selectedEquities.csv` by default, or `--infilename`) with tickers as the first column/index — the format produced by [buildEquityFiles.py](../buildEquityFiles.py). Optionally appends `SPY` when `-spy` is passed.
2. Resolves the comparison start date from `--startdate`, defaulting to January 1st of the current year.
3. Downloads daily closing prices for each ticker via `pandas_datareader` (IEX data source) from the start date to today.
4. Computes portfolio returns assuming equal weighting across all tickers:
   - **YTD/to-date return** — mean daily return × number of business days since start date, dot-producted with equal weights.
   - **Annualized return** — mean daily return × 250 trading days, dot-producted with equal weights.
5. Normalizes each ticker's price series to start at 100 (`price / price[0] * 100`) so relative performance is directly comparable on one chart.
6. Plots all normalized series on one line chart, with the legend sorted by each ticker's final (most recent) relative value, a horizontal reference line at 100 (breakeven), and a title showing the start date, YTD return %, and annualized return %.
7. Saves the chart as a PNG (`_portfolioComparison.pdf`/`--outfilename` by default) to `<root_dir>\_output\<output_sub_dir>` and prints the two return figures to console.

### Configuration

Read from `config.ini` under `[stocksPortfolioCompsGraphAndReturns]` and `[Common]`: `root_dir`, `output_dir`, `output_sub_dir`, `input_file_name`, `output_file_name`.

The data root drive is auto-selected based on hostname: drive `D:` on hosts starting with `RGEK-LAPTOP-`, otherwise `C:`.

### Usage

```
python stocksPortfolioCompsGraphAndReturns.py [--tickers STX,AMAT,LNG] [--startdate 2018-01-01] [--infilename path.csv] [--outfilename out.png] [-spy true]
```

- `--tickers` (`-t`) — optional comma-separated ticker list; if omitted, tickers are read from the input CSV.
- `--startdate` (`-sd`) — optional comparison start date (`YYYY-MM-DD`); defaults to Jan 1 of the current year.
- `--infilename` (`-ifn`) — optional path to the input ticker CSV; defaults to the configured `input_file_name`.
- `--outfilename` (`-ofn`) — optional output chart file name; defaults to the configured `output_file_name`.
- `-spy` — optional; when passed (any value), appends `SPY` to the ticker list for comparison against the market.

### Note

Uses `pandas_datareader`'s IEX data source, which has been discontinued/retired — fetching price data will fail unless the data source in the script is updated to a currently supported provider.
