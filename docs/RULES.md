# Project rules (for you and any AI coding assistant)

## Working
1. Read PRD.md, ARCHITECTURE.md and MEMORY.md before coding.
2. One small task at a time. Run it, test it, commit it.
3. Do not add a library or feature without writing the reason in MEMORY.md.
4. Never accept code you cannot explain line by line in a viva.

## Code
- Type hints and short docstrings. Small functions.
- No hard-coded paths or keys. Use a config file and `.env`.
- Format and lint with ruff. Tests with pytest.
- Commit messages like `feat: add URL entropy feature`.
- Work on branches and merge with pull requests.

## Machine learning
- Deduplicate before splitting.
- Group URL splits by registered domain, so one domain is never in both train and test.
- Fit TF-IDF and scalers on training data only.
- Tune and choose thresholds on validation only. Use the test set at the end.
- Always compare with a simple baseline.
- Fix random seeds and record dataset versions and dates.
- A score near 100% means investigate, not celebrate.
- Never invent or round up a metric.

## Security and privacy
- Never fetch or open submitted or dataset URLs.
- Never log email content.
- Never commit data, secrets or personal emails.
- The UI says "low risk", not "safe".

## Prompt to give an AI assistant
> Follow docs/RULES.md and docs/ARCHITECTURE.md. Work only on the current task in docs/MEMORY.md. First explain your plan in 5 lines, then write the code and tests. Tell me what you are unsure about.
