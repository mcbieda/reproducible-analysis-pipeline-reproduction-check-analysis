# Iris Analysis Pipeline — Reproduction Check

## Overall Goal and Results

**Can an independently generated analysis pipeline reproduce the same results as the original?**

This repository is a reproduction check for
[`reproducible-analysis-pipeline`](https://github.com/mcbieda/reproducible-analysis-pipeline).
It reimplements the final iris analysis stage from the same specification and the same
QC-filtered input data, rather than copying the original code.

**What is being tested?**

The goal is to test whether a specification-driven, AI-assisted reimplementation can reproduce
the same analytical outputs as the reference implementation. This mirrors a common professional
data-analysis workflow: an initial analysis produces results, and a second QC/reproduction pass
checks whether those results can be independently regenerated.

**What changed between repositories?**

The implementation code differs substantially from the original repository. The input data,
analysis specification, and expected analytical outputs are held constant.

**What was the result?**

The reproduced outputs match the original analytical results exactly: descriptive statistics,
model accuracy, confusion matrix, train/test split sizes, and input file MD5. The only expected
differences are run-specific metadata such as timestamp and git commit hash.

---

## Project Overview

This repository contains a specification-driven reimplementation of the final analysis stage
from an iris analysis pipeline. Given a QC-filtered CSV of iris measurements, the pipeline
produces descriptive statistics, exploratory charts, a multinomial logistic regression model,
and a self-contained HTML report with embedded provenance metadata.

The primary goal is not to introduce a new statistical analysis. The goal is to verify that an
independent implementation, built from the same specification rather than copied from the
original code, reproduces identical analytical results.

---

## Relationship to the Original Repository

| | Original | This repository |
|---|---|---|
| Repository | `reproducible-analysis-pipeline` | `reproducible-analysis-pipeline-reproduction-check-analysis` |
| Purpose | Reference implementation | Independent reproduction check |
| Input | QC-filtered iris CSV | Same input file |
| Implementation | Original code | Reimplemented from specification |

The original repository contains a four-stage pipeline:

1. data preparation
2. ID mapping
3. QC merge
4. final analysis

This repository implements only the final analysis stage, which is the analytically significant
component being checked. It receives the same QC-filtered CSV that the original pipeline
produces and is expected to yield identical outputs.

---

## What This Repository Reproduces

This repository reproduces the following outputs from the original analysis pipeline:

- **Descriptive statistics**: per-class mean, median, and sample standard deviation for all
  four iris measurements
- **Bar chart**: grouped mean ± SD by measurement and class
- **Scatter plot**: petal length vs petal width across all samples
- **Logistic regression model**: multinomial softmax logistic regression on petal features,
  using an 80/20 stratified train/test split with `random_state=42`
- **Decision boundary plots**: visualizations of model behavior on the test set and full dataset
- **HTML report**: self-contained report embedding all charts as base64 PNGs, with provenance
  fields including input file path, MD5 hash, run timestamp, and git commit

The descriptive statistics are intentionally implemented without NumPy or pandas in order to
make the calculation logic explicit.

---

## How to Run

```bash
python scripts/run_analysis.py path/to/input.csv