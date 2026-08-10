# Machine Learning Academic Projects

## Overview
This repository groups smaller academic Machine Learning notebooks that are worth preserving, but
are not yet strong enough to stand alone as portfolio repositories.

## Why this collection exists
- some notebooks show real learning value but remain too small or too dependent on Colab
- grouping them prevents overstating their maturity
- the collection creates a cleaner path for gradual refactoring and future promotion of stronger work

## Current contents
- `New and used Cars` -> preserved as `notebooks/original/new_and_used_cars_original.ipynb`

## Positioning
The projects in this collection are intentionally presented as academic labs, exploratory studies or
 compact model experiments. They are not framed as production-grade pipelines unless they are
 refactored further.

## Repository structure
```text
machine-learning-academic-projects/
|-- README.md
|-- requirements.txt
|-- .gitignore
|-- src/
|   `-- cars_case_study.py
|-- tests/
|   `-- test_cars_case_study.py
|-- scripts/
|   |-- bootstrap_data.py
|   |-- rebuild_notebooks.py
|   `-- validate_notebook.py
|-- notebooks/
|   |-- used_cars_certification_case_study.ipynb
|   `-- original/
|       `-- new_and_used_cars_original.ipynb
|-- docs/
|   `-- new_and_used_cars_assessment.md
|-- data/
|   |-- raw/
|   |   `-- .gitkeep
|   `-- processed/
|       `-- .gitkeep
`-- reports/
    `-- .gitkeep
```

## Publishing guidance
- keep notebooks with weak problem framing inside this collection
- promote a project to its own repository only after the target, dataset, features and validation
  strategy are clearly justified
- prefer honest documentation over inflated claims

## Rebuilt case study

The collection now includes a reproducible notebook rebuilt from the original idea while being honest
about the missing private CSV:

- `notebooks/used_cars_certification_case_study.ipynb`

Generate the synthetic dataset, run the tests and validate the notebook with:

```bash
python scripts/bootstrap_data.py
python scripts/rebuild_notebooks.py
pytest
python scripts/validate_notebook.py notebooks/used_cars_certification_case_study.ipynb
```
