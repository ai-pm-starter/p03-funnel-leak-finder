# Sprint 3 retro

Nov 28, 2026 · PM: Prashant

## Keep
- **Statistics first, AI second.** Leaks and lost revenue come from code; the model only explains. That made "0 made-up numbers" achievable and checkable.
- **Planting known leaks as the eval.** It found two real bugs in the leak finder's pair rule and one in the eval itself (pair label order), which a "looks right" demo would never have shown.
- **Logging misses honestly.** The quality bar (3.9/5) is reported as not met, with the reason and the next step, rather than lowering the bar.
- **Saved brief for the default view.** The demo never depends on Gemini being available, which mattered: it was overloaded for hours on Nov 26.
- **One issue at a time, closed with a summary comment.** The issue history reads like a project log.

## Stop
- **Trusting a planted-leak helper without checking it.** The first version rounded down per row and made leaks far too easy to find. Check the eval tooling as carefully as the product.
- **Retrying blindly on errors.** Retries during the overload burned the free daily quota. Now a 503 retries, a 429 switches to the fallback model, and a hung call times out after 90 s.
- **Unstated changes to a bar.** The recall bar was changed with a reason and the old number kept, which is right; next time agree both bars before running the eval.

## Try
- **Prompt v3:** one change per experiment, aimed directly at the top cause; re-score with the PM, not only the AI.
- **PM scores at least a sample of the rubric.** AI-scored rubrics are useful but generous; a few human scores anchor them.
- **Agree pass bars that fit real data** before the eval (e.g. "#1 among new leaks" from the start).
- **Plan for free-tier limits up front:** budget Gemini calls per day across all projects (P2's digest, P3's evals and demo share the quota).
