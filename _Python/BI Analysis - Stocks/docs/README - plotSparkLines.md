# plotSparkLines.py

For a list of ticker symbols, downloads price history and renders a "sparkline" chart (5yr / 1yr / 1mo mini price plots side by side) per ticker, plus a summary report table sorted by IV Gauge percentile.

### What it does

1. Parses the ticker list from `--tickers` (comma-separated), defaulting to `SPY, MU, GLD` if omitted.
2. Optionally loads an IV Gauge CSV (`--ivgauge_file`) with implied-volatility percentile/description per symbol, and a correlation CSV (`--corr_file`, whitespace-delimited — e.g. the `_ws.txt` output from [buildEquityFiles.py](buildEquityFiles.py) run through [stocks_corr.py](stocks_corr.py)) with each symbol's correlation to a reference series (e.g. S&P 500).
3. If `--corr_constraint` is given (an expression using `x` as the correlation column, e.g. `x < 0.5`), filters the ticker list down to the intersection with symbols matching that constraint.
4. Writes the resolved ticker list to a comma-delimited file (`output_file_tickerlist`).
5. For each ticker:
   - Downloads 5yr, 1yr, and 1mo daily closing price history via `pandas_datareader` (IEX data source).
   - Plots the three time ranges as sparklines (no axes) in one row using `matplotlib`.
   - Looks up the ticker's IV Gauge value/description and S&P correlation (if the corresponding files were supplied) and embeds them into the output PNG filename via `%sym%`, `%ivg%`, `%spycorr%`, `%timestamp%` placeholders.
   - Saves the chart PNG to `<root_dir>\_output\<output_sub_dir>`.
6. Builds a summary table (`prettytable`) of all tickers with symbol, IV Gauge description, IV Gauge %, and S&P correlation %, sorted by IV Gauge % descending, and writes it to a report text file (`output_file_full_report`).

### Configuration

Read from `config.ini` under `[plotSparkLines]` and `[Common]`: `root_dir`, `output_dir`, `output_sub_dir`, `output_file_name`, `output_file_tickerlist`, `output_file_full_report`.

The data root drive is auto-selected based on hostname: drive `D:` on hosts starting with `RGEK-LAPTOP-`, otherwise `C:`.

### Usage

```
python plotSparkLines.py --ivgauge_file <path> --corr_file <path> [--tickers SPY,MU,GLD] [--corr_constraint "x < 0.5"] [--title <name>]
```

- `--ivgauge_file` (`-ivg`) — required. Path to IV Gauge CSV (header row 1, indexed by symbol); pass an empty string to skip.
- `--corr_file` (`-corr`) — required. Path to correlation CSV (whitespace-delimited); pass an empty string to skip.
- `--tickers` (`-t`) — optional comma-separated ticker list; defaults to `SPY,MU,GLD`.
- `--corr_constraint` (`-cc`) — optional filter expression against the correlation column, e.g. `x < 0.5`.
- `--title` (`-ttl`) — optional; when set, substitutes `%title%`/`%timestamp%` into the ticker-list and report output filenames.

### Note

Uses `pandas_datareader`'s IEX data source, which has been discontinued/retired — fetching price data will fail unless the data source in the script is updated to a currently supported provider.
