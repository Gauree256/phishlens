# Architecture

## Tech stack
| Layer | Choice |
|---|---|
| Language | Python 3.11+ |
| Data | pandas, NumPy, tldextract |
| ML and NLP | scikit-learn, XGBoost, TF-IDF; DistilBERT only as an offline comparison |
| Explanations | XGBoost feature contributions (SHAP values) |
| API | FastAPI, Pydantic, Uvicorn |
| Frontend | HTML, CSS, vanilla JavaScript served by FastAPI |
| Quality | pytest, ruff, GitHub Actions |
| Deploy | Docker, Render |

FastAPI is chosen over Flask for input validation and automatic API docs.

## Online flow
```mermaid
flowchart TD
  U[User: URL or email] --> API[FastAPI: validate and limit]
  API --> P[Parser]
  P --> UF[URL features]
  P --> TF[Email text features]
  P --> R[Rule checks]
  UF --> UM[URL model]
  TF --> EM[Email model]
  UM --> F[Risk engine]
  EM --> F
  R --> F
  F --> X[Explanation builder]
  X --> OUT[Score, band, reasons]
```

## Training pipeline
```mermaid
flowchart LR
  A[Raw data] --> B[Clean and deduplicate]
  B --> C[Leakage audit]
  C --> D[Grouped train, validation, test split]
  D --> E[Baselines]
  E --> G[XGBoost and tuning]
  G --> H[Calibrate and pick thresholds on validation]
  H --> I[Final test once, plus external test]
  I --> J[Save model and metrics]
```

## Datasets
| Use | Source | Watch out |
|---|---|---|
| URLs | PhiUSIIL, UCI id 967 (about 134,850 legitimate, 100,945 phishing, CC BY 4.0): https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset | Label 1 = legitimate, so flip it. Legitimate URLs all look like https://www., so models can cheat |
| Extra URL test | PhreshPhish: https://huggingface.co/datasets/phreshphish/phreshphish | Large; read the dataset card and sample it |
| Fresh phishing | OpenPhish community feed: https://openphish.com | Check terms; save the date |
| Popular domains | Tranco: https://tranco-list.eu | Domains only, not full links |
| Emails | Curated sets on Zenodo: https://zenodo.org/records/8339691 | Old mail; some "positive" labels mean spam, not phishing |

Also hand-collect about 200 **hard legitimate URLs** (bank logins, long document links, password reset pages).

## URL features (start with about 25)
Length of URL, host and path; count of dots, hyphens, digits, `@`, `%`; subdomain count; IP address as host; punycode (`xn--`); URL shortener; TLD type; entropy of host; words like login, verify, secure, update; brand name outside the registered domain.

Remove scheme and `www.` before features, then test what changes.

## Email features
TF-IDF of subject and body (word 1-2 grams), plus: urgency words, credential or payment requests, generic greeting, link count, sender and link domain mismatch.

For .eml: Reply-To differs from From, visible link text differs from real link, SPF/DKIM/DMARC results in `Authentication-Results`. Headers can be forged, so treat them as hints.

## Risk engine
```
URL:    p = 1 - (1 - p_url) * (1 - r)
Email:  p = 1 - (1 - p_text) * (1 - p_worst_link) * (1 - r)
score = round(100 * p)
```
`r` is the sum of rule weights, capped at 0.5. This combination assumes the signals are independent, which is not fully true, so check the final score on validation data. Also compare it with a small logistic regression that learns the combination.

| Score | Band |
|---|---|
| 0-29 | Low risk |
| 30-69 | Suspicious |
| 70-100 | High risk |

These are starting cut-offs. Tune them on validation data. The score is a risk indicator; only call it a probability if calibration of the **final** score supports that.

## API
| Method | Path | Body |
|---|---|---|
| POST | /api/v1/scan/url | `{"url": "..."}` |
| POST | /api/v1/scan/email | `{"sender": "", "subject": "", "body": ""}` |
| POST | /api/v1/scan/eml | file upload |
| GET | /api/v1/model-info | metrics and versions |
| GET | /health | status |

```json
{"score": 86, "band": "high",
 "reasons": [{"code": "BRAND_IN_SUBDOMAIN", "text": "A brand name appears outside the real domain", "weight": "strong"}],
 "model_version": "url-1.0"}
```

## Folder structure
```
phishlens/
  app/            main.py, schemas.py, routes/, static/
  phishlens/      url_features.py, email_parser.py, email_features.py,
                  rules.py, risk.py, explain.py
  training/       prepare_data.py, train_url.py, train_email.py, evaluate.py, attacks.py
  notebooks/
  models/         saved models and metrics.json
  tests/
  data/           ignored by Git
  docs/           these documents
  Dockerfile  requirements.txt  README.md  .gitignore  .github/workflows/ci.yml
```
Training and serving must import the **same** feature code.

## Security
No server-side fetching of user URLs (avoids SSRF). Escape all user text in the UI. Never make submitted links clickable; show them as `hxxp://example[.]com`. Limit body and file size. Load only model files you created, since joblib files can run code.
