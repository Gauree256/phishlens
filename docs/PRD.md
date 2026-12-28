# PhishLens: Product Requirements

## Overview
PhishLens scores URLs and emails for phishing risk (0 to 100) and lists the warning signs behind each score. It is evaluated on data split by domain and by source, so reported numbers reflect unseen cases.

## Problem
Phishing links and emails look legitimate and a bare "safe / unsafe" answer does not explain anything. Many public phishing classifiers also report near-perfect accuracy that comes from dataset artefacts, such as differences in how legitimate and phishing URLs happen to be written.

## Scope (version 1)
- Score a single URL from its text alone.
- Score an email (sender, subject, body) and every link inside it.
- Optional: analyse an uploaded `.eml` file (headers and link-text mismatch).
- REST API, simple web UI, and a model card page.

## Out of scope
- Opening or crawling submitted URLs.
- Attachment scanning, mailbox access, user accounts.
- Storing submitted URLs or email text.

## Requirements
| ID | Requirement | Priority |
|---|---|---|
| F1 | URL in, score + band + reasons out | Must |
| F2 | Email in, score + band + reasons out | Must |
| F3 | Extract and score each link in an email | Must |
| F4 | `.eml` upload with header and link checks | Should |
| F5 | Documented REST API | Must |
| F6 | Model card page (data, metrics, limits) | Should |
| F7 | Batch URL scan from CSV | Could |
| F8 | Browser extension | Could |
| F9 | LLM-written summary of reasons (never changes the score) | Could |

## Non-functional requirements
- URL scan under 500 ms and email scan under 2 s on a warm server.
- Runs within 512 MB RAM.
- Email text is neither stored nor logged.
- Input size limits and rate limiting.
- Usable on a phone screen.

## Success measures
| Measure | Target |
|---|---|
| URL recall at 1% false positive rate, domain-grouped test | 85% or more |
| Email F1 on a held-out source | 85% or more |
| Calibration | Reliability plot and Brier score reported |
| Test coverage of features, rules and API | 70% or more |

Targets are goals. Measured results are reported as they are, including misses.

## Risks
| Risk | Mitigation |
|---|---|
| Dataset artefacts inflate scores (found: every legitimate URL in PhiUSIIL starts with `https://www.`) | Leakage audit, grouped splits, external test data |
| Phishing patterns change | Time-based test set, retraining notes |
| Scope growth | All "Must" items before any "Could" |
| Users over-trust a low score | UI says "low risk", never "safe" |
