# qa-android-app — Manual QA of an Android app

A structured manual-testing project: test plan, **40 designed test cases**, defect-report template, ADB/logcat
guide and a results summarizer. App under test: **Markor** (open-source Markdown/to-do notes app, install from F-Droid).

## Status — read this first
This repo is **scaffolding**. The 40 test cases are designed, but **every result is blank ("Not run")** until
you execute them on a real phone. Nothing here is a claimed test result. Do not quote numbers anywhere
until `scripts/summarize_results.py` reports them from your own data.

## Layout
| Path | What it is |
|---|---|
| `docs/TEST_PLAN.md` | Scope, environment, approach, severity scale (fill the bracketed fields) |
| `docs/test_cases.csv` | 40 cases (AND-001..040): steps, expected result, result column |
| `docs/ADB_CHEATSHEET.md` | Install, logcat, screenshots, battery simulation |
| `docs/TEST_SUMMARY_TEMPLATE.md` | Copy to `TEST_SUMMARY.md` when done |
| `defects/TEMPLATE.md` | Copy to `defects/DEF-001.md`, etc. for each bug you find |
| `evidence/` | Screenshots, recordings and logcat captures |
| `scripts/build_test_cases.py` | Regenerates the CSV (this wipes results, so don't re-run after testing) |
| `scripts/summarize_results.py` | Counts real results and defects from the CSV and `defects/` |

## How to use it
1. Install Markor on your Android phone; fill in device/version in `docs/TEST_PLAN.md`.
2. Work through `docs/test_cases.csv`; set the result column to Pass / Fail / Blocked and add the date.
3. For each Fail: save evidence, copy `defects/TEMPLATE.md` to `defects/DEF-00N.md`, and put the ID in the CSV.
4. Run `python scripts/summarize_results.py` and copy those numbers into your summary and resume.
5. Optional: if you find a genuine bug, report it upstream at the Markor GitHub issue tracker.

## Honesty note
If a test passes, record Pass. If you find no bugs, say so. An accurate report of 0 defects beats an invented one.
