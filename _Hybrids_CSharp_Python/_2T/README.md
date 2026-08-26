# _2T

A take-home tech assignment (see [Tech Assignment.txt](2T/Tech%20Assignment.txt)): import a US county demographics CSV into DynamoDB, then let a client filter and cross-tabulate the data. Implemented as a C# WinForms app (DynamoDB admin/query UI) paired with a Python import script.

### Assignment

> Write a program to consume a county data CSV file. Model a DynamoDB table to store its contents. Clients need to filter data by state, and by state + county. Write a function to consume a state's data from DynamoDB and cross-tabulate two percentage fields — `EDU685213` (Bachelor's degree or higher, age 25+) and `POP815213` (language other than English spoken at home, age 5+) — counting counties into every 10th-percentile bucket on each axis.

### Architecture

```
2T/ (C#, WinForms)                    import_data/ (Python)
───────────────────                   ─────────────────────
main.cs (Form)                        import_data.py
  - DynamoDB table admin UI             - reads county_facts CSV
    (create/describe/delete/scan/       - converts rows to typed dicts
     query table)                         (ints/Decimals/strings)
  - loadData button                     - wipes & batch-writes the
    → Process.Start(python.exe)           DynamoDB table via boto3
  - state/area combo-box filters
  - JSON-formatted results view
CCreateClient.cs / CManipulateTable.cs (DynamoDB_intro namespace)
  - AmazonDynamoDBClient wrapper: createClient, CreateTable,
    DeleteTable, DescribeTable, ScanTable, QueryTable (all async)
CUtils.cs
  - app path resolution, external python.exe process launcher
```

- **`2T/`** — the WinForms client (`2T.sln` / `2T.csproj`, .NET Framework 4.6.1), using the AWS SDK (`Amazon.DynamoDBv2`) and `Newtonsoft.Json` for pretty-printing results. `Ddb_Intro` (`CCreateClient.cs`, `CManipulateTable.cs`) is a thin static wrapper around the DynamoDB client for table lifecycle operations and scans/queries. `main.cs` wires UI buttons to those calls, plus a "Load Data" button that shells out to `import_data.py` to (re)populate the table.
- **`import_data/`** — `import_data.py` parses a county-facts CSV (`data/county_facts_sm.csv` or `data/county_facts_kaggle.csv`) via `csv.DictReader`, coercing each column to `int`, `Decimal`, or `str` as appropriate (DynamoDB has no native float type, hence `Decimal`), then uses `boto3` to clear and batch-write the target table. Table key is `fips` (number) + `area_name` (string) — see `main.cs`'s `createTableToolStripMenuItem_Click`.

### Data

`import_data/data/county_facts_sm.csv` (and the larger `county_facts_kaggle.csv`) — US county-level demographic/economic facts, one row per county, keyed by FIPS code.

### Client workflow

1. **Test/connect** — "Test Local DB Connection" pings DynamoDB Local on `localhost:8000` (see `App.config`'s `endpoint_url`) and creates a client.
2. **Create table** — "Create Table" builds a table named from the textbox, with `fips` (HASH) + `area_name` (RANGE) keys.
3. **Load data** — "Load Data" runs `import_data.py --f <csv_file> --t <table_name> --u <endpoint_url>` to wipe and repopulate the table from CSV.
4. **Scan** — "Scan Table" pulls all items into memory and populates the state dropdown from the distinct `state_abbreviation` values.
5. **Filter** — selecting a state populates the area/county dropdown (`btnSelectArea`); "Select by State" and "Select by State + Area" filter the in-memory scan results and display them as formatted JSON. `btnSelectByStateQry` shows an equivalent server-side `QueryRequest` example (though it queries by a hardcoded `fips`, not by state).
6. **Cross-tab** — `crossTab()` sets up 10-percentile buckets (0–10, 11–20, ... 91–100) for the assignment's cross-tabulation, though as written it only computes a single count for one field/range and does not yet build the full 2D bucketed table or wire into the UI.

### Running it

- **Client**: open `2T/2T.sln` in Visual Studio, restore NuGet packages (`packages.config`), build/run `2T` (targets .NET Framework 4.6.1). Requires a local DynamoDB (e.g. DynamoDB Local listening on port 8000, per `App.config`'s `endpoint_url`) — `java -Djava.library.path=./DynamoDBLocal_lib -jar DynamoDBLocal.jar -inMemory`.
- **Python import**: run from `import_data/`:
  ```
  python import_data.py --csv_file data\county_facts_sm.csv --table_name <table> --endpoint_url http://localhost:8000
  ```
  Requires `boto3`. Normally invoked automatically by the client's "Load Data" button.

### Notes / known limitations

- **Hardcoded machine names**: `CUtils.run_python_cmd` only resolves a Python interpreter path for hostnames `RGEK-LAPTOP-01`/`02` (via `App.config`'s `PythonExe_01`/`PythonExe_02`); on any other machine it silently no-ops.
- **`crossTab()` is incomplete**: it defines the 10-percentile buckets but only evaluates a single fixed range (`EDU685213` between 0 and 10) rather than iterating both fields across all bucket pairs, and isn't called from any UI element.
- **`btnSelectByStateQry_Click`** queries by a hardcoded `fips = 1001` rather than the selected state, so it demonstrates the `QueryRequest` API shape rather than fulfilling the "query by state" requirement (that's covered by the in-memory scan filters instead).
- **Destructive import**: `import_data.py`'s `batch_write` deletes every existing item in the target table before writing, so re-running "Load Data" against a shared/non-test table would wipe it.
