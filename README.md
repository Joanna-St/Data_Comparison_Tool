# Data Comparison Tool

A Python + Streamlit tool for comparing two versions of the same dataset (e.g. tracker survey waves).

## What it does

- Upload two CSV files and optionally specify an ID column per file
- **With ID column:** structural diff + row-by-row value comparison + per-column frequency comparison
- **Without ID column:** structural diff + per-column frequency comparison
- Output: downloadable Excel report with multiple sheets

## Stack

- Python, pandas, openpyxl, Streamlit

## Project structure

```
app.py          # Streamlit UI and orchestration
reader.py       # CSV loading
comparator.py   # Diff logic
reporter.py     # Excel report generation
models.py       # Shared data types
```

## Setup

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Status

In development. Local CSV testing in progress.
