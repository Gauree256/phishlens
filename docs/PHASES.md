# Phases: 12 weeks, 14 December 2026 to 7 March 2027
Plan for 10 to 15 hours a week. Do not start a phase until the previous "Done when" is true.

## Week 1 (14-20 Dec): setup
**Do:** install Python, VS Code, Git, Docker. Create the GitHub repo and folders. Copy these files into `docs/`. Open 3 reference repos with gitdiagram.
```
python -m venv .venv
# Windows:  .venv\Scripts\activate
# Mac/Linux: source .venv/bin/activate
pip install pandas scikit-learn xgboost tldextract fastapi uvicorn python-multipart pytest ruff jupyter
pip freeze > requirements.txt
```
**Done when:** first commit pushed; you can explain the architecture aloud.

## Week 2 (21-27 Dec): data and leakage audit
**Do:** download data; check missing values, duplicates, class balance; compare URL length, https, www and path between classes. Start saving the fresh phishing feed weekly with dates.
**How:** `notebooks/01_eda.ipynb`, then move cleaning into `training/prepare_data.py`.
**Done when:** a one-page audit lists what the model could cheat on.

## Weeks 3-4 (28 Dec - 10 Jan): URL model
**Do:** write `url_features.py` with tests. Make a grouped split. Train logistic regression, then char n-gram, then XGBoost.
```python
ext = tldextract.TLDExtract(include_psl_private_domains=True)
groups = df.url.map(lambda u: ".".join(p for p in (ext(u).domain, ext(u).suffix) if p))
gss = GroupShuffleSplit(n_splits=1, test_size=0.15, random_state=42)
```
Split again for validation. Calibrate on validation data (scikit-learn 1.6+: `CalibratedClassifierCV(FrozenEstimator(model))`), ideally using a different part from the one used for thresholds.
**Experiment:** train with and without scheme/`www`, and record the difference.
**Done when:** `metrics.json` has precision, recall, F1, PR-AUC, recall at 1% FPR.

## Weeks 5-6 (11-24 Jan): email model
**Do:** merge email sources into `text, label, source`. Remove duplicates. Train TF-IDF + logistic regression, then XGBoost with extra features. Hold one whole source out each time, using sources that contain both classes or a matched pair of sources. Optionally fine-tune DistilBERT in Colab and compare quality, size and speed.
**Also:** update your resume and **start applying**.
**Done when:** you have a table of random split vs held-out source results.

## Week 7 (25-31 Jan): rules, risk score, explanations
**Do:** write `rules.py`, `risk.py`, `explain.py`. Get contributions with `booster.predict(dmatrix, pred_contribs=True)` and map feature names to sentences.
**Done when:** 20 sample inputs give sensible scores and reasons.

## Week 8 (1-7 Feb): API
**Do:** FastAPI routes, Pydantic validation, size limits, rate limit, .eml parsing with Python's `email` library.
```
uvicorn app.main:app --reload      # then open http://127.0.0.1:8000/docs
```
**Done when:** API tests pass, including empty, huge and odd inputs.

## Week 9 (8-14 Feb): web UI
**Do:** build the screens in DESIGN.md. Test on your phone.
**Done when:** a friend can use it without help.

## Week 10 (15-21 Feb): ship
**Do:** Dockerfile, GitHub Actions (ruff and pytest on each push), deploy on Render. Make the start command use the `$PORT` variable.
**Done when:** the public link works and memory stays within limits.

## Week 11 (22-28 Feb): stand out
**Do, in this order:**
1. `attacks.py`: add `www`, `https`, lookalike letters, extra subdomains, shorteners; polite rewording for emails. Report how many attacks get through.
2. Fix the biggest weakness and measure again.
3. Test on the fresh, later-dated data.
4. Only if time remains: Chrome extension or LLM summary. Email text is untrusted and can contain instructions to the LLM, so send only reason codes to it.
**Done when:** you have a before-and-after table.

## Week 12 (1-7 Mar): present
**Do:** README (problem, demo GIF, diagram, results, limitations, setup), model card, 2-minute video, college report, viva practice.
**Done when:** a stranger understands the project from the README in 60 seconds.

## If you fall behind
Cut in this order: extension, LLM summary, DistilBERT, .eml upload. Never cut testing or the leakage audit.
