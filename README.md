# Iris Analysis Pipeline — Reproduction Check  

## OVERALL GOAL AND RESULTS
This repository started with a spec document, CLAUDE.md (which had minimal instructions), and an input data file. Using these documents, this repo shows reproduction of the analysis found in [reproducible-analysis-pipeline](https://github.com/mcbieda/reproducible-analysis-pipeline). Notably, the code does differ in each of these repos in significant ways, but the end analysis results are the same.

Overall, I am replicating a typical data analysis process such as I use in my professional work: there is a data analysis phase leading to a subset of relevant results and then validation of those results (note that there is always validation during the original process; this is about a deeper second QC stage). In "agentic engineering", these initial results would be suspect and need to be verified and validated. One way of doing this is to re-create the results from a simple description. That is the process here. 


---

## Project Overview

This repository contains a specification-driven reimplementation of a single-stage iris analysis
pipeline. Given a QC-filtered CSV of iris measurements, the pipeline produces descriptive
statistics, exploratory charts, a multinomial logistic regression model, and a self-contained
HTML report with embedded provenance metadata.

The primary goal is to verify that an independent implementation, built from the same
specification rather than copied from the original code, reproduces identical analytical
results.

---

## Relationship to the Original Repository

| | Original | This repository |
|---|---|---|
| Repository | `reproducible-analysis-pipeline` | `reproducible-analysis-pipeline-reproduction-check-analysis` |
| Purpose | Reference implementation | Independent reproduction check |
| Input | QC-filtered iris CSV | Same input file |
| Implementation | Original code | Re-implemented from specification |

The original repository contains a four-stage pipeline (data preparation → ID mapping → QC
merge → analysis). This repository implements only the final analysis stage, which is the
analytically significant component. It receives the same QC-filtered CSV that the original
pipeline produces and is expected to yield identical outputs.

---

## What This Repository Reproduces

- **Descriptive statistics**: per-class mean, median, and sample standard deviation (hand-rolled,
  no NumPy or pandas) for all four iris measurements
- **Bar chart**: grouped mean ± SD by measurement and class
- **Scatter plot**: petal length vs petal width across all samples
- **Logistic regression model**: multinomial softmax logistic regression on petal features,
  80/20 stratified train/test split (`random_state=42`), with decision boundary plots
- **HTML report**: self-contained report embedding all charts as base64 PNGs, with provenance
  fields (input file path, MD5 hash, run timestamp, git commit)

---

## How to Run

```bash
python scripts/run_analysis.py path/to/input.csv
```

The input CSV must contain columns: `sepal_length`, `sepal_width`, `petal_length`,
`petal_width`, `class`, `QC_CALL`. Rows where `QC_CALL != PASS` are filtered out
automatically.

**Dependencies**: `matplotlib`, `numpy`, `scikit-learn`

---

## Outputs

All outputs are written to `outputs/`:

| File | Description |
|---|---|
| `iris_stats.txt` | Descriptive statistics (text) |
| `iris_means.png` | Grouped bar chart: mean ± SD by class |
| `iris_scatter.png` | Scatter plot: petal length vs petal width |
| `iris_logreg.txt` | Logistic regression report (accuracy, confusion matrix) |
| `iris_logreg.png` | Decision boundary — test set |
| `iris_scatterplot_withboundaries.png` | Decision boundary — all data |
| `iris_report.html` | Self-contained HTML report with embedded images and provenance |

---

## Validation / Results Comparison

A point-by-point comparison of this repository's HTML report output against the original
reference output is in [`docs/pipeline_reproduction_check.md`](docs/pipeline_reproduction_check.md).

Summary of findings:

- **All analytical values match exactly**: descriptive statistics (12 class × variable
  combinations), model accuracy (test-set: 0.9643, full-dataset: 0.9706), confusion matrix,
  train/test split sizes, and input file MD5.
- **Expected differences**: run timestamp and git commit hash, which are inherently
  run-specific.

Detailed validation documentation is in [docs/VALIDATION.md](docs/VALIDATION.md).

---

## Scope and Limitations

- This is a **specification-driven reproduction check**, not a fully independent statistical
  design review. The analytical methods (logistic regression formulation, train/test split
  strategy, summary statistics) are specified by the original pipeline and reproduced here
  as written.
- This repository does not validate the scientific appropriateness of the methods, only that
  the implementation faithfully reproduces the specified outputs.
- Reproducibility is contingent on consistent library versions. Pinned versions are specified
  in `requirements.txt` (matplotlib 3.10.5, numpy 2.1.3, scikit-learn 1.8.0).

---

## Repository Structure

```
scripts/
  run_analysis.py           # Entry point; orchestrates the pipeline
src/iris/
  data.py                   # CSV loading and QC filtering
  stats.py                  # Hand-rolled descriptive statistics
  charts.py                 # Bar chart and scatter plot
  model.py                  # Logistic regression and decision boundary plots
  report.py                 # Self-contained HTML report generation
docs/
  spec-iris-analysis-pipeline.md   # Authoritative pipeline specification
  README-methods.md                # Statistical methods background
  pipeline_reproduction_check.md   # Output comparison against reference
data_derived/
  iris-samples-id-mapped-qc-filtered.csv   # QC-filtered input (from original pipeline)
outputs/                    # All generated analysis outputs
```
