# Roadmap (28 December 2026 to 14 March 2027)

Week 1 (setup) is complete: repository, environment, FastAPI health and placeholder scan routes, API tests, dataset loaded. About two weeks remain spare before the end of March.

| Week | Dates | Focus | Exit criteria |
|---|---|---|---|
| 2 | 28 Dec - 3 Jan | Data audit | One-page audit of dataset shortcuts; decision on main dataset |
| 3-4 | 4 - 17 Jan | URL model | `metrics.json` with precision, recall, F1, PR-AUC, recall at 1% FPR |
| 5-6 | 18 - 31 Jan | Email model | Table: random split vs held-out source |
| 7 | 1 - 7 Feb | Rules, risk score, explanations | 20 sample inputs give sensible scores and reasons |
| 8 | 8 - 14 Feb | API | Tests pass, including empty, oversized and malformed input |
| 9 | 15 - 21 Feb | Web UI | Usable on desktop and phone without help |
| 10 | 22 - 28 Feb | Docker, CI, deploy | Public link works within memory limits |
| 11 | 1 - 7 Mar | Attack tests | Before-and-after robustness table |
| 12 | 8 - 14 Mar | README, report, demo | Project understandable from the README alone |

## Week 2: data audit
Findings so far on PhiUSIIL (235,795 rows): label 1 = legitimate (134,850), 0 = phishing (100,945); 425 duplicate URLs; every legitimate URL starts with `https://www.`, versus 48.7% (`https://`) and 41.5% (`www.`) of phishing URLs.

Remaining:
1. Check URLs that appear with both labels.
2. List columns and mark those derived from page HTML (excluded from features).
3. Rule-based baseline: "starts with `https://www.` means legitimate".
4. Per-class checks: presence of a path, URL length, top TLDs, share of bare homepages.
5. Review the PhreshPhish dataset card; decide the main dataset and the external test set.
6. Start dated snapshots of a fresh phishing feed.

## Weeks 3-4: URL model
Features in `phishlens/url_features.py` with unit tests. Labels converted so that `is_phish = 1` for phishing. Domain-grouped train, validation and test split using the registered domain (tldextract). Models: logistic regression, character n-grams, XGBoost. Calibration and thresholds on validation data. Experiment: with and without scheme and `www.`.

## Weeks 5-6: email model
Sources merged into `text, label, source`, deduplicated, and each source's positive label checked (phishing vs spam). TF-IDF with logistic regression, then XGBoost with extra features. Leave-one-source-out evaluation. Optional DistilBERT comparison in Colab. Resume updated with measured numbers.

## Weeks 7-9: product
`rules.py`, `risk.py`, `explain.py` (contributions via `booster.predict(dmatrix, pred_contribs=True)`). Real API routes with Pydantic request and response models, models loaded once at start-up, size limits, rate limiting, `.eml` parsing. UI as described in DESIGN.md.

## Week 10: deployment
Dockerfile, GitHub Actions running ruff and pytest on each push, deployment on Render using the `$PORT` variable. Current free-tier limits are checked before deploying.

## Week 11: robustness
`attacks.py` applies URL changes (adding `www`, `https`, lookalike characters, extra subdomains, shorteners) and email rewording, and reports the share that evades detection. The weakest point is fixed and re-measured, and the model is tested on later-dated data.

## Scope control
If time runs short, work is dropped in this order: browser extension, LLM summary, DistilBERT, `.eml` upload. Testing and the leakage audit are not dropped.
