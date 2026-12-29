# Project log
 
## Status
- Phase: Week 2, data audit
- Done: repository, environment, FastAPI health and placeholder scan routes, 3 API tests, PhiUSIIL audit (shortcuts, columns, rule baseline), main dataset chosen (PhreshPhish)
- In progress: pulling a small URL-only sample from PhreshPhish and auditing it
 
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
| PhreshPhish | not downloaded yet | 666,315 (train 498,255; test 168,060) | Has `url`, `label`, `date`, `target`; full data is huge because of the HTML column, so only a URL-only sample will be used |
 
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
1. Pull a small URL-only sample from PhreshPhish and audit it the same way as PhiUSIIL.
2. Clean the data (remove duplicates, flip labels so 1 = phishing).
3. Write `url_features.py` with tests.