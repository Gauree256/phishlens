# Product Requirements Document: PhishLens

## Problem
People receive fake links and emails that steal passwords and money. A simple "safe/unsafe" answer does not teach them why, and many student models look accurate only because of flaws in their data.

## Users
| User | Need |
|---|---|
| Student or employee | "Is this link or email safe? Why?" |
| Developer | An API that returns score and reasons |
| Evaluator or recruiter | Proof the system was built and tested properly |

## Goals
1. Score URLs and email content from 0 to 100.
2. Show the top warning signs in plain English.
3. Report honest performance, including failures.
4. Run as a public web app and API.

## Non-goals (version 1)
Not an antivirus or a replacement for Google Safe Browsing. No attachment scanning. No visiting submitted websites. No reading a user's mailbox. No mobile app.

"Phishing website detection" in v1 means judging the website's **address**. Page-content analysis is a stretch goal because fetching hostile pages is risky.

## Functional requirements
| ID | Requirement | Priority |
|---|---|---|
| F1 | Submit a URL, get score, band, reasons | Must |
| F2 | Submit subject, sender and body, get score and reasons | Must |
| F3 | Extract every link in an email and score each | Must |
| F4 | Upload a .eml file and check headers and link-text mismatch | Should |
| F5 | REST API with documentation | Must |
| F6 | "Model card" page showing metrics and limits | Should |
| F7 | Batch URL check from CSV | Could |
| F8 | Chrome extension | Could |
| F9 | LLM-written summary of the reasons (never changes the score) | Could |

## Non-functional requirements
- URL response under 500 ms on a warm server; email under 2 s.
- Runs within 512 MB RAM.
- Email text is not stored or logged.
- Input size limits and rate limiting.
- Works on mobile screens.

## Success measures (targets, not promises)
| Measure | Target |
|---|---|
| URL recall at 1% false positive rate, grouped test | 85% or more |
| Email F1 on a held-out source | 85% or more |
| Calibration | Reliability plot close to the diagonal; Brier score reported |
| Test coverage of features, rules and API | 70% or more |
| Delivery | Live link, README, 2-minute video, report |

If a target is missed, report the real number and explain why. That is a valid result.

## Risks
| Risk | Response |
|---|---|
| Biased datasets | Audit first, grouped and external tests |
| Phishing changes over time | Time-based test set, retraining notes |
| Too much scope | Finish all "Must" items before any "Could" |
| College exams | Week 11 is partly a buffer |
| Users trust a low score blindly | Say "low risk", never "safe" |
