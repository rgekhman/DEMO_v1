# BI Analysis - Stocks

## buildEquityFiles.py

Builds a frequency distribution of equity ticker symbols from a folder of TradeStation scan CSV exports, then splits the universe into watch lists above/below the mean occurrence count.

### What it does

1. Reads every `*.csv` file in the configured `csv_dir` (auto-detecting each file's text encoding via `chardet`).
2. Concatenates all files into one DataFrame and groups by `Symbol`, counting how many times each ticker appears across the scan files (i.e. how many scans/days it showed up in).
3. Sorts symbols by occurrence count, descending, and computes the mean count.
4. Writes several output files to `<root_dir>\_output\<output_sub_dir>`:
   - **`_universe.csv`** — all symbols with their counts, sorted by frequency.
   - **`_aboveMean.csv`** / **`_belowMean.csv`** — symbols split by whether their count is above or below the mean.
   - **`_<folder>_above_mean.txt`** / **`_<folder>_below_mean.txt`** — comma-delimited ticker lists formatted as TradingView watch lists.
   - **`_<folder>_above_mean_ws.txt`** — same as the above-mean list but space-delimited, for pasting into [Portfolio Visualizer's asset correlation tool](https://www.portfoliovisualizer.com/asset-correlations).

### Configuration

Settings are read from `config.ini` under the `[BuildEquityFiles]` and `[Common]` sections: `root_dir`, `csv_dir`, `output_dir`, `output_sub_dir`, and the various output file name templates (`%env%` is substituted with the `--folder` argument).

The data root drive is auto-selected based on hostname: drive `D:` on hosts starting with `RGEK-LAPTOP-`, otherwise `C:`.

### Usage

```
python buildEquityFiles.py --folder <name>
```

`--folder` (`-f`) is required and is substituted into the `%env%` placeholder in the above/below-mean watch list output filenames (e.g. to tag a run by date or scan name).
