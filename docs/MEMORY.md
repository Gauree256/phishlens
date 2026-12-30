# Project log
 
## Status
- Phase: Week 2, data audit
- Done: repository, environment, FastAPI health and placeholder scan routes, 3 API tests, PhiUSIIL audit (shortcuts, columns, rule baseline), main dataset chosen (PhreshPhish)
- In progress: finishing the Week 2 notes; next is Week 3 (URL features and model)

## Decisions
| Date | Decision | Reason |
|---|---|---|
| 14 Dec 2026 | FastAPI instead of Flask | Request validation and automatic docs |
| 14 Dec 2026 | Submitted URLs are never fetched | Safety (SSRF) |
| 14 Dec 2026 | Deploy on Render | Free Docker web service; limits to be checked |
| 28 Dec 2026 | No database in v1 | Nothing needs storing; email text must not be kept |
| 28 Dec 2026 | Features from URL or email text only | The running app cannot open pages |
| Week 2 | Keep only `URL` and `label` from PhiUSIIL | The other columns are page-derived or suspicious; features must be computable from the URL text alone |
| Week 2 | PhiUSIIL is not the only training source | Its legitimate URLs are all short homepages starting with `https://www.` |
| Week 2 | Use PhreshPhish as the main URL data (a sample), and keep PhiUSIIL for the audit and extra phishing URLs | In PhreshPhish the safe URLs have paths and not all start with `https://www.`, unlike PhiUSIIL where every safe URL is a short homepage. Needs its own audit before training |
 
## Data
| Dataset | Downloaded | Rows | Notes |
|---|---|---|---|
| PhiUSIIL | 28 Dec 2026 | 235,795 | label 1 = legitimate (134,850), 0 = phishing (100,945); 425 duplicate URLs; 56 columns |
| PhreshPhish | Week 2 (URL-only sample streamed) | 666,315 in total; sampled 20,000 train and 7,000 test | Columns used: `url`, `label`, `date`, `target`. Train 4 Jul 2024 to 8 Sep 2025, test 8 Sep to 16 Dec 2025; the HTML column is never loaded |
 
Findings:
- Every legitimate URL starts with `https://www.`. Among phishing URLs, 48.7% start with `https://` and 41.5% contain `www.`.
- No legitimate URL has a path (0%). 27.2% of phishing URLs do.
- Legitimate URLs are short and tightly grouped: 15 to 57 characters, mean 26.2. Phishing URLs: mean 45.7, maximum 6,097.
- 0 URLs appear with conflicting labels, so the 425 duplicates are harmless copies. They will be removed before splitting.
- A rule with no machine learning gets accuracy 0.995 and phishing recall 0.989, so a model trained on this file can reach 99%+ by learning these shortcuts and would likely do much worse on real links.
 
## Column decision
- 29 columns need the webpage itself (title, favicon, images, forms, scripts, links, lines of code and similar). The running app never opens a page, so they are not used.
- 4 columns look like reference-based scores: `URLSimilarityIndex`, `CharContinuationRate`, `TLDLegitimateProb`, `URLCharProb`. Not used until I check how they were built on the UCI variable table.
- Only `URL` and `label` are kept. All other features are computed by my own `url_features.py`, so training and serving use the same code.
 
## Experiments
| Date | Model | Data and split | Recall at 1% FPR | F1 | Notes |
|---|---|---|---|---|---|
| Week 2 | Rule: starts with `https://www.` and has no path | all rows, no split | not measured | not measured | accuracy 0.995, phishing recall 0.989 |
| Week 2 | Rule: has a path means safe (PhreshPhish) | 20,000 train sample, no split | not measured | not measured | accuracy 0.720 |
| Week 2 | Rule: host starts with www means safe (PhreshPhish) | 20,000 train sample, no split | not measured | not measured | accuracy 0.752; always guessing safe gives 0.554 |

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
1. Clean the data: lowercase and normalise URLs, remove duplicates, make label 1 = phishing.
2. Write `url_features.py` with tests.
3. Make a domain-grouped validation split inside the train sample.

## PhreshPhish findings (20,000-row train sample)
- 11,070 safe and 8,930 phishing, close to the full train split's mix.
- Safe: 97.8% https, 58.5% www, 92.8% have a path. Phishing: 87.1% https, 4.1% www, 53.8% have a path.
- All phishing URLs have a scheme; 1.6% of safe URLs have none.
- Length: safe mean 61 (max 503), phishing mean 52 (max 2,544).
- 0 duplicates and 0 conflicting labels in the sample.
- Train dates 4 Jul 2024 to 8 Sep 2025; test dates 8 Sep to 16 Dec 2025; 0 shared URLs. A time-based split is built in.
- Shortcuts to test: www, path, missing scheme. Plan: remove scheme and www before features and compare, and test on hand-collected legitimate homepages.
- Single-feature rules: "has a path means safe" gets 72.0% accuracy and "host starts with www means safe" gets 75.2% (always guessing safe gets 55.4%), versus 99.5% for the PhiUSIIL rule. No single URL feature separates the classes here.