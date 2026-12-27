"""Count real results from docs/test_cases.csv and the defects/ folder.
Run after you have executed the tests:  python scripts/summarize_results.py"""
import csv
from collections import Counter
from pathlib import Path

root = Path(__file__).resolve().parent.parent
rows = list(csv.DictReader((root / "docs" / "test_cases.csv").open()))
res = Counter((r["Result (Pass/Fail/Blocked)"] or "Not run").strip().capitalize() for r in rows)
defects = sorted(p.name for p in (root / "defects").glob("DEF-*.md"))

print(f"Test cases total : {len(rows)}")
for k in ("Pass", "Fail", "Blocked", "Not run"):
    print(f"  {k:<8}: {res.get(k, 0)}")
executed = len(rows) - res.get("Not run", 0)
print(f"Executed         : {executed}")
print(f"Defect reports   : {len(defects)}  {defects}")
missing = [r["ID"] for r in rows if r["Result (Pass/Fail/Blocked)"].strip().lower() == "fail" and not r["Defect ID"].strip()]
if missing:
    print("WARNING: failed cases with no Defect ID:", ", ".join(missing))
if executed < len(rows):
    print("NOTE: not all cases are executed yet. Only quote numbers on your resume that this script prints.")
