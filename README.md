# Funnel Leak Finder

> For growth PMs: finds where an online shop's funnel leaks, for whom, and what to test next. Statistics find the leaks; Gemini writes the brief.

**Live demo:** [funnel-leak-finder.streamlit.app](https://funnel-leak-finder.streamlit.app/) · **PM:** Prashant · **Status:** Sprint 3, in progress

## The problem
Dashboards show that conversion is low, not where people leave, for whom, or what to try next. Finding one leak by hand takes days of slicing GA4 data. See [docs/01-problem.md](docs/01-problem.md).

## What it does
<demo GIF>

## Results
| Metric | Target | Result |
|---|---|---|
| | | |

## How it works
Architecture diagram + 3–5 bullets.

## Key product decisions
- **The app reads summary tables, not live BigQuery:** no Google credentials on the public demo, no risk to the free quota, faster, and evals are reproducible. See [ADR-001](docs/decisions/ADR-001-summary-tables-vs-live-bigquery.md).

## Limitations & what's next

## Built with
Python · Streamlit · Google Gemini (free tier) · [Google Merchandise Store GA4 sample](https://developers.google.com/analytics/bigquery/web-ecommerce-demo-dataset) (BigQuery public dataset, obfuscated)

## Run locally
```bash
cp .env.example .env   # add your Gemini key (optional: without it, everything but the AI brief works)
pip install -r requirements.txt
streamlit run app/app.py   # opens http://localhost:8501
```

**Rebuild the data (optional, laptop only):** the app reads `data/funnel_daily.csv`, which is already in the repo. To rebuild it from BigQuery you need a free Google Cloud project in the BigQuery sandbox (no card):
```bash
pip install -r requirements-data.txt
gcloud auth application-default login   # sign in with Google; stays on your laptop
# set GCP_PROJECT in .env
python scripts/build_data.py            # scans about 1.2 GB of the 1 TB free monthly quota
```
