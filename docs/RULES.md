# Engineering conventions

## Code
- Type hints and short docstrings; small functions.
- Paths and keys come from configuration or `.env`, not from code.
- ruff for formatting and linting; pytest for tests.
- Commit messages in the form `feat: ...`, `fix: ...`, `test: ...`, `docs: ...`, `chore: ...`, with a short reason in the body when it is not obvious.
- Direct commits to `main` during setup; feature branches and pull requests from Week 3.
- Notebook outputs are cleared before commit (`jupyter nbconvert --clear-output --inplace <file>`).

## Machine learning
- Features come only from URL or email text, computed by the project's own code. Dataset columns derived from page HTML are not used, because the running app never opens a page.
- Deduplicate and resolve conflicting labels before splitting.
- URL splits are grouped by registered domain.
- TF-IDF and scalers are fitted on training data only.
- Thresholds and calibration use validation data; the test set is used once at the end.
- Every model is compared against a simple baseline, including a rule-based one.
- Random seeds are fixed; dataset versions and download dates are recorded.
- Near-perfect scores trigger an investigation before they are reported.
- Reported metrics are exactly the measured values.

## Security and privacy
- Dataset and submitted URLs are handled as text only and are never opened.
- Email content is never logged or stored.
- Data, secrets, personal emails and outputs containing phishing links are never committed.
- The UI says "low risk", not "safe".

## AI assistance
AI tools were used for planning, explanations and code review. The code, tests, experiments and write-ups are written, run and checked by the author. (Edit this paragraph so it matches what is true, and follow the college's rules on AI use.)
