# cleanTSDataFiles.py

Cleans TradeStation scan CSV exports in place by stripping the "Powered by TradeStation" footer line and normalizing line endings, so the files can be reliably consumed by [buildEquityFiles.py](buildEquityFiles.py) and other downstream scripts.

### What it does

1. Resolves the scan folder to clean from `config.ini`, section `[CleanTSDataFiles]`, key `csv_dir` (`$folder$` is substituted with the `--folder` argument).
2. For every `*.csv` file in that folder:
   - Reads it as `utf-16-le` (TradeStation's export encoding).
   - Drops any line containing `"Powered by TradeStation"`.
   - Converts `\r\n` line endings to `\n`.
   - Overwrites the file in place with the cleaned content (still `utf-16-le`).
3. Prints the number of files processed.

### Configuration

Read from `config.ini` under `[CleanTSDataFiles]`:
- `csv_dir` — path template containing a `$folder$` placeholder, e.g. `C:\Users\rgekh\Documents\TradeStation 10.0\Scans\Equities\$folder$.tsscan\_csv`.

### Usage

```
python cleanTSDataFiles.py --folder <name>
```

`--folder` (`-f`) is required and is substituted into the `$folder$` placeholder to locate the TradeStation scan's `_csv` directory.

### Note

This script overwrites the source CSV files directly — there is no backup step, so run it on files that can be safely regenerated from TradeStation if needed.
