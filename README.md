# MyCodeSamples (DEMO_v1)

A portfolio of code samples and reference projects spanning full-stack .NET/Angular
development, Python, and AI/cloud architecture.

## Related repos

Newer work, demonstrating AI-assisted development, lives as standalone repos rather
than as folders here:

- **[FXDashboard_Demo](https://github.com/rgekhman/FXDashboard_Demo)** — Angular /
  ASP.NET Core Web API / WPF code samples from FXDashboard, a forex zone-based
  OANDA trading dashboard
- **[ACHRDC_Cloud_Pipeline_Demo](https://github.com/rgekhman/ACHRDC_Cloud_Pipeline_Demo)** —
  an Azure-native reference architecture for a modern ACH/RDC transaction processing
  pipeline (architecture docs, diagram, and Bicep infra stub), designed to replace a
  legacy system handling up to 20M transactions/day
- **[PMGAME_Demo](https://github.com/rgekhman/PMGAME_DEMO)** — an AI-graded PM
  scenario trainer: a FastAPI app that quizzes a 224-question PMP-style scenario
  bank and scores open-ended responses via Azure OpenAI

## In this repo

- **`_Hybrids_CSharp_Python/`** — projects pairing a C# front end with a Python backend:
  - `CoinReader_v2` — a coin-recognition prototype: a C# WinForms webcam client paired
    with a Python SIFT/OpenCV feature-matching pipeline that identifies a coin's
    denomination against a library of reference images
  - `_2T` — a take-home assignment: a C# WinForms admin/query UI over DynamoDB, with
    a Python script that imports and cross-tabulates US county demographics data
- **`_Python/`** — standalone Python work:
  - `BI Analysis - Forex` / `BI Analysis - Stocks` — market-data analysis scripts
    (equity file building, correlation, histograms, sparklines)
  - `Full Stack Dev` — Fyyur, a Flask/PostgreSQL venue-and-artist booking site
  - `_RSI based reversals` — a Streamlit app that charts live Forex price action
    against RSI to spot consolidation zones and trend reversals across 27 currency pairs
  - `Interview_Solutions` — coding-interview solutions (Amazon, Exiger, FLYR)
  - `Galvanize (edu)` — coursework from Galvanize's data science program
