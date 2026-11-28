# Funnel Leak Finder

> For growth PMs: finds **where** an online shop's funnel leaks, **for whom**, **how much revenue** it costs, and **what to test next**. Statistics find and size the leaks; Gemini writes the brief from those numbers only.

**Live demo:** [funnel-leak-finder.streamlit.app](https://funnel-leak-finder.streamlit.app/) · **PM:** Prashant · **Status:** v0 shipped Nov 28, 2026 (Sprint 3) · **Cost:** €0

![Demo: funnel, ranked leaks and the AI brief](docs/images/demo.gif)

## The problem
A growth PM can see in the dashboard that conversion is low. They can't see **where** in the funnel people leave, **for whom** (mobile? paid traffic? new visitors? one country?) or **what to try next**. Finding one leak means slicing GA4 by step, device, channel, country and visitor type by hand, which typically takes days of analyst time or doesn't happen. Meanwhile the team tests random ideas instead of the step that loses the most money. Full problem statement: [docs/01-problem.md](docs/01-problem.md).

## What it does
On the public **Google Merchandise Store** GA4 data (Google's own online shop, Nov 2020 – Jan 2021: 360k sessions, $362k revenue):

1. **Pick a date range** → see the funnel: visit → view item → add to cart → checkout → payment info → purchase.
2. **Ranked leaks:** every segment (device, country, channel, new vs returning, and pairs like *mobile × referral*) that converts significantly worse than the rest of the shop at a step, **sized in lost revenue**.
3. **AI brief for the top 5:** for each leak, likely causes *specific to that segment*, what to check this week, and an A/B test with its metric.

**Top finding on the real data:** new visitors reach payment info from checkout at **43.9%**, against **81.7%** for everyone else: up to **$104.6k** of lost revenue. The brief points to forced sign-in and late shipping costs, and suggests testing a prominent guest checkout. (Returning visitors always convert better, so this is an upper bound: the brief says so.)

## Results
Eval: [docs/04-evals.md](docs/04-evals.md). Five known leaks were **planted** in copies of the real data, and 11 AI briefs were checked.

| Metric | Target | Result |
|---|---|---|
| Finds planted leaks (#1 among new leaks) | ≥ 4/5 | **4/5 ✓** (5/5 found at the exact segment) |
| False alarms | 0 | 1 (borderline segment, logged) |
| Made-up numbers in AI briefs | 0 | **0 in 11 briefs ✓** |
| AI brief quality (rubric, 1–5) | ≥ 4 | **3.9 ✗** (prompt v2; v1 was 3.6) |
| Report on screen | < 30 s | instant for the saved view; 25–130 s live, depending on Gemini load |
| Live demo | link | **✓** |
| Cost | €0 | **€0** |

**What the eval changed:**
- **A bug in the leak finder's pair rule** hid one planted leak behind its parent segment. Fixed by comparing each pair with what *both* parents predict: recall went from 3/5 to 4/5, and noisy pairs on the real data dropped from 13 leaks to 8.
- **Prompt v2** made the causes segment-specific (specific 3.75 → 4.38, grounded 4.0 → 4.88). What still holds quality back is the experiments: they bundle several changes and stay generic at the top of the funnel. The next idea is logged (one change per test, aimed at the top cause).
- **The fallback model writes weaker briefs** (the only 2/5 came from it), so the app now says when it was used.

The brief-quality scores were given by Claude (AI) at the PM's request, with a written reason for each score in [`evals/rubric-v2.csv`](evals/rubric-v2.csv).

## How it works
```mermaid
flowchart LR
  BQ[(GA4 sample<br/>BigQuery)] -- "SQL, once (laptop)" --> T[data/funnel_daily.csv<br/>day × segment, 1.3 MB]
  T --> F[Funnel]
  T --> L[Leak finder<br/>statistics, no AI]
  L --> R[Top 5 leaks<br/>numbers as text]
  R --> G[Gemini brief<br/>JSON]
  G --> C{Number check}
  C --> A[Streamlit app]
  F --> A
  L --> A
```
- **A chain, not an agent:** fixed steps. The model never sees raw data, only the top 5 leaks with every number pre-formatted.
- **Leak finder** ([app/leaks.py](app/leaks.py)): for each step × segment, a one-sided two-proportion test against the rest of the shop, Benjamini–Hochberg correction for testing hundreds of segments, ≥ 300 sessions and ≥ 10% worse. Pairs must be 10% worse than their two parents predict. Lost revenue = extra buyers if the segment converted like the rest × its revenue per buyer.
- **No made-up numbers:** the prompt says to copy numbers exactly, and a checker flags any number in the brief that wasn't in the input. 0 so far.
- **Free-tier friendly:** one Gemini call per brief, a saved brief for the default view, a 24 h cache, a fallback model when the main one is overloaded, and a cap of 8 live briefs a day on the public demo.

Design details: [docs/03-ai-design.md](docs/03-ai-design.md).

| | |
|---|---|
| ![Overview](docs/images/app-overview.png) | ![Leaks](docs/images/app-leaks.png) |

## Key product decisions
- **Statistics find the leaks; AI only explains them.** Numbers a PM acts on must be trustworthy, so they come from code. The model adds what code can't: likely causes and experiments.
- **The app reads summary tables, not live BigQuery:** no Google credentials on the public demo, no risk to the free quota, faster, and evals are reproducible. [ADR-001](docs/decisions/ADR-001-summary-tables-vs-live-bigquery.md).
- **Changed the recall bar mid-eval, on purpose:** "in the top 5" penalised the tool for the real leaks being bigger than the planted ones. The new bar is "#1 among new leaks". Both are reported. [docs/04-evals.md](docs/04-evals.md).
- **Ship v2 even though the quality bar isn't met:** better on 3 of 4 dimensions and never worse; the gap is documented, not hidden.

## Limitations and what's next
- **Brief quality is 3.9/5**, below the 4/5 bar. Experiments are the weak part. Next: prompt v3 (one change per experiment, aimed at the top cause), and a PM re-score.
- **Public sample data,** fixed in time and partly obfuscated: 21% of channel values are hidden, and channel is *first-touch* only.
- **Segments aren't controlled for each other:** a mobile leak can partly be a country leak. The pair rule helps but doesn't fully solve this.
- **"New visitor" leaks are upper bounds,** because part of the gap is intent.
- **Next (v1 ideas):** connect a shop's own GA4 export with a daily refresh ([ADR-001](docs/decisions/ADR-001-summary-tables-vs-live-bigquery.md), option C); page- and product-level leaks; track whether the suggested experiments actually win.

## Built with
Python 3.13 · pandas · SciPy · Streamlit + Plotly · Google Gemini (`gemini-3.6-flash`, fallback `gemini-3.1-flash-lite`, free tier) · BigQuery sandbox · [Google Merchandise Store GA4 sample](https://developers.google.com/analytics/bigquery/web-ecommerce-demo-dataset) (BigQuery public dataset, obfuscated, no personal data) · Streamlit Community Cloud

## Run locally
```bash
git clone https://github.com/ai-pm-starter/p03-funnel-leak-finder.git
cd p03-funnel-leak-finder
cp .env.example .env   # add your Gemini key (optional: without it, everything but the AI brief works)
pip install -r requirements.txt
streamlit run app/app.py   # opens http://localhost:8501
```

**Tests:** `pip install -r requirements-data.txt && python -m pytest -q` (8 tests: leak finder + app, no Gemini calls).

**Eval:** `python evals/run_eval.py` (planted leaks, no AI) · `python evals/run_eval.py --briefs` and `python evals/rerun_briefs.py v2` (Gemini briefs) · `python evals/make_rubric.py`.

**Rebuild the data (optional, laptop only):** the app reads `data/funnel_daily.csv`, which is already in the repo. To rebuild it from BigQuery you need a free Google Cloud project in the BigQuery sandbox (no card):
```bash
gcloud auth application-default login   # sign in with Google; stays on your laptop
# set GCP_PROJECT in .env
python scripts/build_data.py            # scans about 1.2 GB of the 1 TB free monthly quota
```
