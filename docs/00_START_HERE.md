# PhishLens: read this before you start

## 1. Project in one line
PhishLens takes a URL or an email, gives a risk score from 0 to 100, explains the warning signs in plain English, and **proves with honest tests how far the score can be trusted**.

## 2. Mentor, senior developer and recruiter review of your idea
**Good:** real problem, mixes ML, NLP and backend, easy to demo, easy to explain in a viva.

**Weak as written:** "URL classifier + XGBoost + Flask" is very common. A recruiter may have seen many of them. A 99% accuracy claim can even hurt you, because a good interviewer will suspect data leakage.

**What makes it strong:**
| Upgrade | Why it matters |
|---|---|
| Data leakage audit | Shows you think like an ML engineer |
| Domain-grouped split and a later "future" test set | Measures real generalisation |
| Recall at 1% false positive rate | The metric a real security product cares about |
| Leave-one-source-out test for emails | Checks the model learned phishing, not the dataset |
| Attack your own model and report what broke | Very good interview story |
| Calibrated score with explanations | The score means something |
| Tests, Docker, CI, live link | Shows you can ship |

**Honest truth:** no project guarantees an internship, and "10/10" comes from depth you can defend, not from the number of features. You also need DSA basics, Python, SQL, ML theory and many applications.

## 3. What already exists on GitHub (study, do not copy)
| Repo | What to learn |
|---|---|
| https://github.com/LeNgocThienY/phishing-url-detector | XGBoost, SHAP, FastAPI, Chrome extension, honest metric tables |
| https://github.com/Akshatkant101/PhishGuard | Calibration, safe page inspection, React dashboard, dataset bias |
| https://github.com/Mauli05/phishing-url-detection | Char n-gram + feature model ensemble, grouped split |
| https://github.com/ollivianguy/phishing-url-detection | **Read first.** Leakage audit and attacks on the model |
| https://github.com/sunilganeshbabu-design/Intelligent_Phising_URL_Detection | Large feature list: SHAP, LIME, email and QR scan |
| https://github.com/yuktah0/phishguard | Simple Flask + SHAP structure |
| https://github.com/akshithaaballal/phishguard | ML combined with rules |
| https://github.com/arusheesingh2004-cell/phishing-detection-ml | Simple beginner-friendly layout |

These features are **already done**: XGBoost on URLs, SHAP, a web UI, a browser extension. So they are your base, not your highlight. Your highlight is section 2.

## 4. GitHub URL shortcuts
Take `github.com/OWNER/REPO` and change it:

| Change to | You get |
|---|---|
| `gitdiagram.com/OWNER/REPO` | Interactive architecture diagram (the visualisation you asked about) |
| `deepwiki.com/OWNER/REPO` | AI-written wiki with chat (the repo must be indexed) |
| `gitingest.com/OWNER/REPO` | Whole repo as text to paste into an AI (large files may be skipped) |
| `gitmcp.io/OWNER/REPO` | Lets your AI coding tool query the repo |
| `github.dev/OWNER/REPO` | VS Code in the browser (or press `.` on the repo page) |
| `github1s.com/OWNER/REPO` | Quick read-only VS Code view |

Also press `t` to find a file and `y` for a permanent link. AI-made diagrams can be wrong, so check them against the code. Do not send private code or secrets to third-party sites.

## 5. Learn before or during the build
1. Python functions, classes, virtual environments, Git branches and commits.
2. pandas basics, train/validation/test split, overfitting.
3. Precision, recall, F1, PR-AUC, ROC-AUC, confusion matrix.
4. Logistic regression, decision trees, gradient boosting, XGBoost.
5. TF-IDF and n-grams; only the idea of transformers at first.
6. URL anatomy: scheme, subdomain, registered domain, TLD, path, query.
7. Email basics: From, Reply-To, SPF, DKIM, DMARC.
8. HTTP, REST, JSON, FastAPI, Docker basics.

## 6. Safety
- **Never open a phishing URL from a dataset in your browser.** Treat it as text.
- Antivirus may flag phishing datasets. Never open attachments from them.
- Do not commit datasets, real personal emails or API keys to GitHub.

## 7. Where to do what
| Work | Place |
|---|---|
| Code | VS Code on your laptop |
| Exploration and training | Jupyter locally, or Google Colab / Kaggle |
| Version control, CI, task board | GitHub, GitHub Actions, GitHub Projects |
| Hosting | Render free web service (sleeps when idle, about 512 MB RAM) |
| Report | Google Docs or Word |

Hugging Face now needs a paid PRO plan for new Docker Spaces, so this plan uses Render. Check current limits before deploying.

## 8. Internship plan (run it alongside the project)
- **By week 6:** resume ready with the URL and email models. Start applying. Do not wait for week 12.
- **Weekly:** 4 to 5 DSA problems, 10 good applications, 2 messages to alumni or engineers.
- **Where:** LinkedIn, Internshala, Wellfound, company career pages, your college placement cell.
- **Target roles:** ML intern, AI engineering intern, data science intern, Python backend intern.
- **Next project, if time:** a small RAG or LLM app with evaluation, which many AI engineering roles ask about.

## 9. Resume entry (fill brackets with YOUR measured numbers only)
**PhishLens: Explainable Phishing Detection** | Python, scikit-learn, XGBoost, NLP, FastAPI, Docker | GitHub | Live demo
- Built URL and email phishing classifiers on [N] samples, reaching [X]% recall at [Y]% false positive rate on a later, unseen test set.
- Audited dataset leakage; fixing it changed [metric] from [A] to [B], giving a realistic estimate of performance.
- Shipped a FastAPI service with calibrated 0-100 risk scores, per-prediction explanations, tests, CI and Docker deployment.

## 10. Interview questions to prepare
1. Why XGBoost and not logistic regression or BERT?
2. What leakage did you find and how did you fix it?
3. Why is accuracy a poor metric here?
4. What does a score of 80 mean? How did you check it?
5. How would an attacker fool your system?
6. Why does your server not visit the submitted URL?
7. How would you retrain as phishing changes?

## 11. College report outline
Abstract, Introduction, Problem statement, Literature survey, Existing vs proposed system, Requirements, Design and diagrams, Implementation, Testing and results, Limitations, Future work, References. Follow your college's format if it differs, and follow its rules on AI assistance.

## 12. Reading order
This file, PRD.md, ARCHITECTURE.md, RULES.md, PHASES.md, DESIGN.md. Update MEMORY.md after every work session.
