# Sprint 3 review: Funnel Leak Finder v0

**Dates:** Nov 26 – 28, 2026 (planned to Dec 6) · **PM:** Prashant · **Demo:** https://funnel-leak-finder.streamlit.app/

## Goal
Show a growth PM where an online shop's funnel leaks, for whom, how much revenue it costs, and what to test, on real public GA4 data, for €0.

## Shipped
| Issue | What |
|---|---|
| P3-01 | Problem statement and success metrics |
| P3-02 | BigQuery sandbox; GA4 sample explored (360k sessions, $362k) |
| P3-03 | Funnel table by day × segment (1.3 MB), totals cross-checked |
| P3-04 | Leak finder: significance test, false-discovery correction, lost revenue (v2 pair rule after the eval) |
| P3-05 | Gemini brief with a number check and a fallback model (prompt v2 after the eval) |
| P3-06 | Streamlit app: funnel, ranked leaks, AI brief; saved brief for the default view |
| P3-07 | Eval: 5 planted leaks, 11 briefs number-checked, rubric on 8 briefs |
| P3-08 | ADR-001: summary tables vs live BigQuery |
| P3-09 | Live on Streamlit Community Cloud, with a daily cap on live AI briefs |
| P3-10 | README, demo GIF, this review and retro, LinkedIn post draft |

## Results vs success metrics
| Metric | Target | Result |
|---|---|---|
| Finds planted leaks (#1 among new) | ≥ 4/5 | **4/5 ✓** |
| Made-up numbers | 0 | **0 in 11 briefs ✓** |
| Brief quality | ≥ 4/5 | **3.9 ✗** |
| Report on screen | < 30 s | ✓ saved view instant; live 25–130 s ✗ when Gemini is busy |
| Live demo | link | ✓ |
| Cost | €0 | ✓ |

## Demo script (2 min)
1. Open the live app: 360k sessions, 1.3% conversion.
2. Funnel: biggest drop is visit → view item (21.5% continue).
3. Leak table: **L1 new visitors at checkout → payment info, 43.9% vs 81.7%, up to $104.6k**.
4. AI brief L1: forced sign-in and late shipping costs; test a prominent guest checkout; caveat that part of the gap is intent.
5. Switch dates to December only: new leak table, "Generate AI brief" (one Gemini call).
