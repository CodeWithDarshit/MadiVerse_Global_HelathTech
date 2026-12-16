# Contributing

1. Read the README, program charter and research-integrity policy.
2. Check existing issues/PRs. Discuss major architectural changes before implementation.
3. Create a focused topic branch from the current default branch.
4. Make a small, reviewable change.
5. Add/update tests and documentation.
6. Run checks locally and include observed results.
7. Open a pull request describing purpose, scope, test evidence, risks and incomplete work.

## Development
```bash
python -m venv .venv
python -m pip install -e ".[dev]"
pytest
ruff check .
```

## Code standards
Readable, typed, small functions; explicit invalid-input handling; minimal dependencies; deterministic fixtures; no secrets or private data; tests for new behavior; documented commands and outputs.

## Research contributions
Include citations, data provenance, methods, environment, assumptions, evaluation, limitations and reproduction steps. Never present generated claims as verified findings.

## Medical/safety-sensitive work
No real diagnosis, treatment, patient triage, clinical automation or regulated-device deployment without qualified review, validation and approvals. Label educational prototypes clearly.

Use descriptive commits such as `docs: add QMI architecture`, `test: cover invalid inputs`, `feat: add provenance record`.
