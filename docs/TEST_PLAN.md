# Test Plan — Manual QA of an Android App (Markor)

> Fill the **[bracketed]** fields as you test. Numbers in your README and resume must come from
> `python scripts/summarize_results.py`.

## 1. Objective
Verify that [Markor, an open-source Markdown/to-do notes app] installs, runs and behaves correctly on a real Android
device, covering core note workflows, formats, search, files, settings, interruptions, upgrade and usability.

## 2. Application under test
| Item | Value |
|---|---|
| App | Markor (F-Droid) |
| Version tested | [e.g. 2.x.x] |
| Older version used for upgrade test | [version] |
| Source / issue tracker | https://github.com/gsantner/markor |

## 3. Test environment
| Item | Value |
|---|---|
| Device | [model] |
| Android version | [e.g. 14] |
| Screen / language | [size, English] |
| Tools | ADB, logcat, device screen recorder, Google Sheets/CSV for results |
| Network | Wi-Fi and airplane mode, as each case requires |

## 4. Scope
**In scope:** the 40 test cases in [`test_cases.csv`](test_cases.csv): install and launch, notes, formats, search,
files, settings, interruptions, upgrade, usability, performance and stability.
**Out of scope:** security testing, cloud sync, devices other than the one above, source-code review.

## 5. Approach
- **Manual, scripted execution:** each case has numbered steps and an expected result; mark Pass / Fail / Blocked.
- **Exploratory sessions:** [N]-minute sessions per area to look for issues outside the scripted cases.
- **Evidence:** screenshot or screen recording for every Fail; `adb logcat` capture for every crash or freeze.
- **Defects:** one file per defect in `defects/` using the template, with severity and priority.
- **Retest:** re-run failed cases after a fix (or note "not fixed") and record the date.

## 6. Entry and exit criteria
- **Entry:** app installed, device charged above 50%, test data folder available.
- **Exit:** every P1 case executed; every failure has a defect report; test summary written.

## 7. Severity and priority
| Severity | Meaning |
|---|---|
| Critical | Crash, data loss, app unusable |
| Major | Feature broken, no reasonable workaround |
| Minor | Feature works with a flaw or workaround |
| Trivial | Cosmetic |

Priority P1–P3 states how soon it should be fixed.

## 8. Risks
- Behaviour can differ between Android versions and manufacturers' skins.
- Interruption cases (calls, low battery) are hard to repeat exactly; record how you triggered them.

## 9. Deliverables
Completed `test_cases.csv`, `defects/DEF-*.md`, `evidence/`, and `docs/TEST_SUMMARY.md`.
