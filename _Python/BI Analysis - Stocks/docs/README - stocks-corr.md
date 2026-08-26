# stocks_corr.py

Builds a Pearson correlation matrix of a list of stock tickers against each other (and specifically against SPY), prints/saves a correlation table, and renders a heatmap.

### What it does

1. Installs required packages at runtime via `_reqs.pip_install_requirements` (`numpy`, `pandas`, `pandas_datareader`, `matplotlib`, `seaborn`, `configparser`, `argparse`).
2. Resolves the ticker list from `--tickers`, defaulting to a preset list of gold/mining stocks (`GLD, NEM, RGLD, KGC, GFI, PVG, HMY, ALIAF, MUX, GSS, GORO, VGZ`); `SPY` is always added if not already present.
3. Computes a start date `--shift_years` back from today (default 5 years).
4. Downloads daily closing prices for each ticker via `pandas_datareader` using the configured `api_host`/`api_key` (IEX), skipping any ticker that fails to fetch.
5. Pivots the combined data into a Date × Symbol close-price table, reorders columns so `SPY` is first, and computes the Pearson correlation matrix across all symbols.
6. Masks the upper triangle (since the matrix is symmetric) and writes the `SPY` correlation column, rounded to 2 decimals, to a text file.
7. Renders the full correlation matrix as a `seaborn` heatmap (figure size auto-scales with ticker count) titled with the run date and correlation window start date, and saves it as a PNG.

### Configuration

Read from `config.ini` under `[stocks_corr]` and `[Common]`: `root_dir`, `output_dir`, `output_sub_dir`, `output_file_name` (heatmap PNG), `output_file_name_txt` (SPY correlation table), `api_key`, `api_host`.

The data root drive is auto-selected based on hostname: drive `D:` on hosts starting with `RGEK-LAPTOP-`, otherwise `C:`.

### Usage

```
python stocks_corr.py [--tickers GLD,NEM,RGLD] [--shift_years 5]
```

- `--tickers` (`-t`) — optional comma-separated ticker list; defaults to the built-in gold/mining stock list. `SPY` is always included.
- `--shift_years` (`-sy`) — optional number of years of price history to use for the correlation window; defaults to 5.

### Notes

- Uses `pandas_datareader`'s IEX data source (`api_host = morningstar` in `config.ini`), which relies on discontinued/legacy endpoints — fetching price data may fail unless updated to a currently supported provider.
- `config.ini` currently stores `api_key` in plain text under `[stocks_corr]`; treat that file as sensitive and avoid committing real credentials.
- Uses `DataFrame.pivot('Date','Symbol','Close')` with positional arguments, which is deprecated/removed in newer pandas versions (requires keyword arguments `index=`, `columns=`, `values=`).
