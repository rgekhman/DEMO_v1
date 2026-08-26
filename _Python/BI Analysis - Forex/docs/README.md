# BI Analysis - Forex

Analyzes MT4-exported Forex CSV data to find intraday volatility and "excitement" patterns by weekday and time-of-day, per currency pair and timeframe.

## What it does

`getMarketPulse.py` reads per-timeframe OHLC CSV files exported from MetaTrader 4, then for each configured timeframe:

1. Filters candles to a date range (`--shift` days back from today, up to today).
2. Excludes Saturday/Sunday candles.
3. Computes per-candle metrics:
   - `OC` — Close minus Open
   - `HL` — High minus Low (volatility)
   - `SignalToNoise` — `OC / HL`
   - `isExciting` — true when `|OC / HL| >= 0.6`
4. Builds a pivot table of average `HL` (volatility) and average `absOC` for "exciting" candles, grouped by week number, weekday, and time-of-day.
5. Writes the result to a CSV, plus a small stats CSV with the mean `SignalToNoise`.

## Requirements

```
pip install -r requirements.txt
```

or run `install_requirements.cmd`.

## Configuration (`config.ini`)

| Section | Key | Meaning |
|---|---|---|
| `Common` | `output_dir` | Base output folder (relative to drive root) |
| `MT4CsvFolder` | `csv_dir` | Folder containing MT4-exported CSVs (start MT4 with `/portable` to access it) |
| `getMarketPulse` | `root_dir` | Root data folder, combined with `output_dir` for the final output path |
| `getMarketPulse` | `output_sub_dir` | Output subfolder |
| `getMarketPulse` | `output_file_name` | Output CSV name template (`%ccy%`, `%timeframe%` placeholders) |
| `getMarketPulse` | `output_file_name_stats` | Stats CSV name template |
| `Oanda` | `account_id`, `access_token` | Oanda API credentials (unused by the current script logic) |

The output drive letter is auto-detected: `D:` when running on a host named `RGEK-LAPTOP-*`, otherwise `C:`.

Input files are expected at `<csv_dir><ccy><timeframe>.csv` (semicolon-delimited, no header), e.g. `EURUSD60.csv`.

## Usage

```
python getMarketPulse.py --ccy EURUSD --timeframes 60,15 --shift -270 [--title "My Title"]
```

| Argument | Required | Description |
|---|---|---|
| `--ccy`, `-ccy` | yes | Currency pair (e.g. `EURUSD`) |
| `--timeframes`, `-tfs` | yes | Comma-separated list of timeframes in minutes (e.g. `240,60,15,5`) |
| `--shift`, `-s` | yes | Days to shift back from today for the start date (e.g. `-270`) |
| `--title`, `-ttl` | no | Optional chart title override |

### Batch run

`updateMarketDataFiles.cmd` runs the script for a fixed list of currency pairs at the `60,15` timeframes with a `-270` day shift, launching one process per pair.

## Output

Two CSVs per timeframe, written to `<drive>:<root_dir><output_dir><output_sub_dir>\`:

- Volatility/excitement pivot data (`_fx[ccy]_tf[timeframe].csv`)
- Signal-to-noise stats (`_fx[ccy]_tf_[timeframe]_stats.csv`)

`CCY Pair Market Pulse.JPG` shows an example of the resulting chart output.

## Notes

- `getDataGrouppedByWeekDayAndTime` uses `pandas` `.dt.weekday_name` / `.dt.week`, which require an older pandas version (removed in pandas 1.0+).
- `plotData` and `plotTestChart2` are unused/experimental plotting helpers; `plotTestChart2` references undefined variables (`women_means`) and will not run as-is.
- `getDataGrouppedByTime` is an unused stub.
