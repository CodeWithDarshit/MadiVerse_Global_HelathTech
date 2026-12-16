# Repository Architecture

## Baseline inspected
The repository initially contained `README.md` and `projects/madi_verse_start.py`. The introductory script is retained as a first exercise; new features should not accumulate in one script.

## Target structure
```text
.
├── README.md
├── pyproject.toml
├── CONTRIBUTING.md
├── SECURITY.md
├── CODE_OF_CONDUCT.md
├── docs/
├── curriculum/{lessons,assessments,progress}/
├── projects/{foundations,qmi,healthtech,bioinformatics,neuroscience,quantum,robotics}/
├── research/{literature_reviews,research_notebooks,protocols,experiment_logs}/
├── src/madiverse/
├── tests/
├── data/
├── presentations/
├── business/{strategy,operations,finance}/
└── .github/{workflows,ISSUE_TEMPLATE}/
```
Create directories as real work requires them; do not add empty folders for appearance.

## Placement
- `curriculum/`: lesson sources, progress and assessments.
- `projects/`: runnable prototypes, each with its own README.
- `research/`: literature notes, protocols, experiment logs and notebooks.
- `src/madiverse/`: reusable Python package code.
- `tests/`: automated tests mirroring package behavior.
- `data/`: only permitted small public/synthetic samples; keep large/private data out of Git.
- `business/`: plans and assumptions, never presented as established operations.
- `docs/`: cross-project architecture and governance.

## Project minimum
Problem/users; scope/non-goals; requirements; architecture/data flow; setup/run instructions; source and dependency policy; tests; data provenance; evaluation and baseline; limitations and risks; reproducibility instructions.

## Workflow and security
Use topic branches and pull requests; keep `main` stable. Review diffs, tests, docs and provenance. Never commit credentials, patient data, confidential datasets or large generated artifacts. Use environment variables and ignored local configuration for secrets. Avoid microservices or advanced infrastructure until a concrete requirement justifies their cost.
