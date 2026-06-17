# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Pipeline overview

This is a four-stage reproducible analysis pipeline built around the Fisher Iris dataset. Each stage feeds the next:

1. **`utilities/iris-modification.py`** — Reads `data/iris.data`, assigns random sample IDs (format `X-DDDD`, letters A–F, digits 0001–8999), generates 4 simulated samples per class (IDs 9000–9999), and writes three files to `data_derived/`.

2. **`utilities/iris-make-map-qc.py`** — Reads `data_derived/iris-all-samples.csv`, randomly drops 6 entries, assigns `FINAL_ID`s (format `FINAL-DDD`, 001–899), adds 8 simulated rows, and produces `iris-id-map.csv` and `iris-qc-calls.csv` in `data_derived/`.

3. **`scripts/iris-merge-and-qc.py`** — Inner-joins samples → ID map (on `sampleID`), then inner-joins → QC calls (on `FINAL_ID`). Writes two CSVs to `data_derived/` and two JSON summaries to `outputs/`.

4. **`scripts/run_analysis.py`** — Loads `data_derived/iris-samples-id-mapped-qc-filtered.csv` (filtered to `QC_CALL == PASS`), runs descriptive stats, generates charts, trains a logistic regression, and writes all outputs including a self-contained HTML report to `outputs/`.

## Running the pipeline

All commands must be run from the project root.

```bash
# Run each stage in order:
python utilities/iris-modification.py
python utilities/iris-make-map-qc.py
python scripts/iris-merge-and-qc.py
python scripts/run_analysis.py

# Override the default input file for the analysis step:
python scripts/run_analysis.py path/to/other.csv
```

## `src/iris/` package

`scripts/run_analysis.py` adds `src/` to `sys.path` at startup. The five modules have strict inter-module import rules:

- `stats.py` and `charts.py` may import `COLUMNS` from `data.py` — nothing else
- `model.py` and `report.py` import nothing from other `iris` modules
- All wiring (passing data between modules) happens exclusively in `run_analysis.py`

`stats.py` hand-rolls mean/median/SD (no numpy or pandas). `report.py` duplicates those implementations rather than importing them, to satisfy the no-cross-import rule.

## Key constraints

- **Never modify** anything in `data/`. It is read-only source data.
- **Random seed 42** everywhere: `random.seed(42)` in both utility scripts; `random_state=42` in the sklearn `train_test_split` in `model.py`.
- Statistics in `stats.py` (and the copies in `report.py`) must remain hand-rolled — no numpy/pandas.
- `data_derived/` holds intermediate pipeline files; `outputs/` holds final analysis outputs and JSON summaries.

## Spec documents

Authoritative specifications for each script live in `docs/`:
- `spec-iris-modification.md`
- `spec-iris-make-idmap-qc-files.md`
- `spec-iris-merge-and-qc.md`
- `spec-iris-analysis-pipeline.md`
- `README-methods.md` — explains why multinomial (softmax) logistic regression is used instead of One-vs-Rest
