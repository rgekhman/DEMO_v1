# removeDuplicateDateFiles.py

Deletes duplicate TradeStation scan CSV files in a folder, keeping only the first file (by modification time) for each unique date.

### What it does

1. Resolves the scan folder to clean from `config.ini`, section `[RemoveDuplicateDateFiles]`, key `csv_dir` (`$folder$` is substituted with the `--folder` argument).
2. Lists all `*.csv` files in that folder, sorted by modification time (oldest first).
3. Derives a "date" key from each file name's first 10 characters (expected date prefix, e.g. `YYYY-MM-DD`).
4. For each unique date, keeps the first file encountered for that date and marks every subsequent file with the same date as a duplicate.
5. Prints and permanently deletes (`os.remove`) all duplicate files, leaving one file per unique date.

### Configuration

Read from `config.ini` under `[RemoveDuplicateDateFiles]`:
- `csv_dir` — path template containing a `$folder$` placeholder, e.g. `C:\Users\rgekh\Documents\TradeStation 10.0\Scans\Equities\$folder$.tsscan\_csv`.

### Usage

```
python removeDuplicateDateFiles.py --folder <name>
```

`--folder` (`-f`) is required and is substituted into the `$folder$` placeholder to locate the TradeStation scan's `_csv` directory.

### Note

This script deletes files directly with no backup or confirmation prompt — run it only on data that can be safely regenerated from TradeStation if needed.
