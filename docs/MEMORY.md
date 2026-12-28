# Project log

## Status
- Phase: Week 2, data audit (from 28 Dec 2026)
- Done: repository, environment, FastAPI health and placeholder scan routes, 3 API tests, dataset loaded in a notebook
- In progress: leakage audit of PhiUSIIL

## Decisions
| Date | Decision | Reason |
|---|---|---|
| 14 Dec 2026 | FastAPI instead of Flask | Request validation and automatic docs |
| 14 Dec 2026 | Submitted URLs are never fetched | Safety (SSRF) |
| 14 Dec 2026 | Deploy on Render | Free Docker web service; limits to be checked |
| 28 Dec 2026 | No database in v1 | Nothing needs storing; email text must not be kept |
| 28 Dec 2026 | Features from URL or email text only | The running app cannot open pages |

## Data
| Dataset | Downloaded | Rows | Notes |
|---|---|---|---|
| PhiUSIIL | 28 Dec 2026 | 235,795 | label 1 = legitimate (134,850), 0 = phishing (100,945); 425 duplicate URLs |

Findings: every legitimate URL starts with `https://www.`; 48.7% of phishing URLs start with `https://` and 41.5% contain `www.`.

Interpretation:

## Experiments
| Date | Model | Data and split | Recall at 1% FPR | F1 | Notes |
|---|---|---|---|---|---|
| | Rule: starts with `https://www.` | all rows | | | to run |

## Notes in my own words
- Why `data/` is in `.gitignore`:
- What HTTP 422 means and who sends it:
- GET vs POST:
- Why the code is in `main.py` and `__init__.py` stays empty:
- Why duplicate URLs are a problem when testing:
- Why a model that learns "starts with https://www. means legitimate" fails on real links:

## Issues and fixes
- A notebook was committed with saved outputs containing phishing links; outputs were cleared and the commit amended before pushing.

## Next
1. Check URLs with conflicting labels; list columns derived from page HTML.
2. Run the rule-based baseline (accuracy, phishing recall).
3. Path and URL-length checks; review the PhreshPhish dataset card.
