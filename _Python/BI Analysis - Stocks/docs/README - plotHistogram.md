# plotHistogram.py

Plots a horizontal bar-chart histogram of ticker symbol occurrence frequency (above the population mean), using the `_universe.csv` output produced by [buildEquityFiles.py](buildEquityFiles.py).

### What it does

1. Counts the number of unique sample dates by scanning `*.csv` file names (first 10 characters, expected to be a date prefix) in the configured `csv_dir` — this becomes the "Sample Cnt" shown in the chart title.
2. Reads `_universe.csv` (symbol, frequency pairs) from `<root_dir>\_output\<input_sub_dir>`.
3. Computes population mean and standard deviation (1σ and 2σ) of the frequency column.
4. Filters to symbols with frequency above the mean, sorted descending by frequency.
5. Renders a horizontal bar chart (`matplotlib`) of the filtered symbols, with vertical reference lines for the mean, mean+1σ, and mean+2σ, and a title showing the run date/time, sample count, and symbol count.
6. Saves the chart as a PNG to `<root_dir>\_output\<output_sub_dir>\<distribFileName>` (e.g. `tickers_distrib.png`, see [tickers_distrib.png](tickers_distrib.png)).

### Configuration

Read from `config.ini` under `[PlotHistogram]` and `[Common]`: `root_dir`, `csv_dir`, `output_dir`, `output_sub_dir`, `input_sub_dir`, `fileName_allEquities`, `distribFileName`.

The data root drive is auto-selected based on hostname: drive `D:` on hosts starting with `RGEK-LAPTOP-`, otherwise `C:`.

### Usage

```
python plotHistogram.py
```

No command-line arguments. Depends on `_universe.csv` already existing in `input_sub_dir`, so run [buildEquityFiles.py](buildEquityFiles.py) first.

### Note

Uses the deprecated `DataFrame.ix` indexer (`df.ix[...]`), which was removed in pandas >= 1.0 — this script requires an older pandas version to run as written.
