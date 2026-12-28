# PhishLens: Architecture

## Stack
| Layer | Choice |
|---|---|
| Language | Python 3.11+ |
| Data | pandas, NumPy, tldextract |
| Models | scikit-learn, XGBoost, TF-IDF; DistilBERT as an offline comparison only |
| Explanations | XGBoost feature contributions (SHAP values) |
| API | FastAPI, Pydantic, Uvicorn |
| Frontend | HTML, CSS, vanilla JavaScript served by FastAPI |
| Quality | pytest, ruff, GitHub Actions |
| Deploy | Docker, Render |
| Storage | None in v1 |

## Request flow
```mermaid
flowchart TD
  U[URL or email] --> API[FastAPI: validate and limit]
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
  A[Raw data] --> B[Clean, deduplicate, resolve label conflicts]
  B --> C[Leakage audit]
  C --> D[Grouped train / validation / test split]
  D --> E[Baselines]
  E --> G[XGBoost and tuning]
  G --> H[Calibration and thresholds on validation]
  H --> I[Final test and external test]
  I --> J[Saved model and metrics.json]
```

## Data
| Use | Source | Notes |
|---|---|---|
| URLs | PhiUSIIL (UCI 967), 235,795 rows | Label 1 = legitimate, 0 = phishing. All legitimate URLs start with `https://www.`. Page-derived columns are not used |
| URLs, candidate or external test | PhreshPhish (Hugging Face) | Dataset card to be reviewed |
| Fresh phishing | OpenPhish community feed | Dated snapshots; check terms |
| Popular domains | Tranco list | Domains only |
| Emails | Curated phishing email sets (Zenodo 8339691) | Labels checked for phishing vs spam |

A small set of hard legitimate URLs (bank logins, long document links, password resets) is collected by hand for testing.

## Features
Features are computed from the URL or email text only, with the same code in training and serving.

- **URL:** lengths of URL, host and path; counts of dots, hyphens, digits, `@`, `%`; subdomain count; IP host; punycode; shortener; TLD type; host entropy; keywords such as login or verify; brand name outside the registered domain; presence of a path. Scheme and `www.` are tested with and without.
- **Email:** TF-IDF of subject and body (word 1-2 grams), urgency and credential language, generic greeting, link count, sender and link domain mismatch.
- **`.eml`:** Reply-To vs From, link text vs real target, SPF/DKIM/DMARC in `Authentication-Results` (headers can be forged, so used as hints).

## Risk engine
```
URL:    p = 1 - (1 - p_url) * (1 - r)
Email:  p = 1 - (1 - p_text) * (1 - p_worst_link) * (1 - r)
score = round(100 * p)
```
`r` is the sum of rule weights, capped at 0.5. The combination assumes independent signals, so the final score is checked on validation data and compared with a small logistic regression that learns the combination.

| Score | Band |
|---|---|
| 0-29 | Low risk |
| 30-69 | Suspicious |
| 70-100 | High risk |

Cut-offs are tuned on validation data. The score is described as a probability only if calibration of the final score supports it.

## API
| Method | Path | Purpose |
|---|---|---|
| GET | /health | Liveness check for hosting and tests |
| POST | /api/v1/scan/url | `{"url": "..."}` |
| POST | /api/v1/scan/email | `{"sender": "", "subject": "", "body": ""}` |
| POST | /api/v1/scan/eml | `.eml` upload |
| GET | /api/v1/model-info | Metrics and versions |

```json
{"score": 86, "band": "high",
 "reasons": [{"code": "BRAND_IN_SUBDOMAIN", "text": "A brand name appears outside the real domain", "weight": "strong"}],
 "model_version": "url-1.0"}
```

## Repository layout
```
app/          main.py, schemas.py, routes/, static/
phishlens/    url_features.py, email_parser.py, email_features.py, rules.py, risk.py, explain.py
training/     prepare_data.py, train_url.py, train_email.py, evaluate.py, attacks.py
notebooks/    exploration
models/       saved models, metrics.json
tests/
data/         not tracked
docs/
```

## Security
- Submitted URLs are never fetched (avoids SSRF).
- User text is escaped in the UI; links are shown defanged (`hxxp://example[.]com`).
- Request body and upload sizes are limited.
- Only self-produced model files are loaded, since joblib files can execute code.
