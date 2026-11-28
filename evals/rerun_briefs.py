"""Rerun briefs with another prompt on the SAME inputs the rubric briefs used, for a fair comparison.

Usage: python evals/rerun_briefs.py v2    → evals/results/<version>/brief-<name>.json (skips ones already saved)
"""
import json
import sys
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "app"))
from report import generate  # noqa: E402

version = sys.argv[1]
load_dotenv(ROOT / ".env")
inputs = {"real": ROOT / "data" / "saved_report.json"}
inputs.update({p.stem.replace("brief-", ""): p for p in sorted((ROOT / "evals" / "results").glob("brief-E[345].json"))})
out_dir = ROOT / "evals" / "results" / version
out_dir.mkdir(parents=True, exist_ok=True)
for name, path in inputs.items():
    out = out_dir / f"brief-{name}.json"
    if out.exists():
        print(f"  {name}: already saved, skipping")
        continue
    data = json.loads(path.read_text())["input"]
    try:
        res = generate(data, prompt_version=version)
    except Exception as e:
        print(f"  {name}: Gemini failed ({type(e).__name__}): {str(e)[:150]}")
        continue
    out.write_text(json.dumps({"input": data, "result": res}, ensure_ascii=False, indent=1))
    print(f"  {name}: {res['model']} {res['seconds']} s, unverified numbers: {res['unverified']}", flush=True)
