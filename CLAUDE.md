# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

This is an iris analysis pipeline. It takes a single CSV input containing iris measurements and a
`QC_CALL` column, filters to `QC_CALL == PASS`, and produces descriptive statistics, charts, a
logistic regression model, and a self-contained HTML report.

## Running the analysis

All commands must be run from the project root.

```bash
python scripts/run_analysis.py path/to/input.csv
```

The input CSV must have columns: `sampleID`, `sepal_length`, `sepal_width`, `petal_length`,
`petal_width`, `class`, `QC_CALL`. Only rows with `QC_CALL == PASS` are used.

## `src/iris/` package

`scripts/run_analysis.py` adds `src/` to `sys.path` at startup. The five modules have strict
inter-module import rules:

- `stats.py` and `charts.py` may import `COLUMNS` from `data.py` — nothing else
- `model.py` and `report.py` import nothing from other `iris` modules
- All wiring (passing data between modules) happens exclusively in `run_analysis.py`

`stats.py` hand-rolls mean/median/SD (no numpy or pandas). `report.py` duplicates those
implementations rather than importing them, to satisfy the no-cross-import rule.

## Key constraints

- **Random seed 42**: `random_state=42` in the sklearn `train_test_split` in `model.py`.
- Statistics in `stats.py` (and the copies in `report.py`) must remain hand-rolled — no numpy/pandas.
- `outputs/` holds all analysis outputs.

## Spec documents

Authoritative specifications live in `docs/`:
- `spec-iris-analysis-pipeline.md`
- `README-methods.md` — explains why multinomial (softmax) logistic regression is used instead of One-vs-Rest
