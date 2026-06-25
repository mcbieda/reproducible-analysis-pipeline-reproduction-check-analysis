# Modified Iris Analysis Pipeline — Reproduction Check

## Overall Goal and Results

**Can an independently coded analysis pipeline reproduce the same results as the original?**

This repository is a reproduction check for
[`reproducible-analysis-pipeline`](https://github.com/mcbieda/reproducible-analysis-pipeline).
It reimplements/recodes the final iris analysis stage from a specification file generated from the analysis and uses the same data, rather than copying the original code. In my professional experience, this maps pretty closely (but at a smaller scale) to the process used in professional exploratory data analysis work.

**What is being tested?**

The goal is to test whether a specification-driven, AI-driven reimplementation can reproduce
the same analytical outputs as the reference implementation. This mirrors a common professional
data-analysis workflow: an initial analysis produces results, and a second QC/reproduction pass
checks whether those results can be independently regenerated.

**What changed between repositories?**

The implementation code differs substantially from the original repository. The final analysis spec was developed after the analysis results were complete. This maps to a frequent pattern in my professional work: we plan analyses, but we only use a subset of those analyses/results in the end. Our validation efforts are aimed at the final set of chosen analyses, not every analysis that was performed. (Note that this pattern fits EDA (exploratory data analysis) well).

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
```

The input CSV must contain the following columns:

- `sepal_length`
- `sepal_width`
- `petal_length`
- `petal_width`
- `class`
- `QC_CALL`

Rows where `QC_CALL != PASS` are filtered out automatically.

**Dependencies**:

- `matplotlib`
- `numpy`
- `scikit-learn`

Pinned versions are listed in `requirements.txt`.

---

## Outputs

All outputs are written to `outputs/`.

| File | Description |
|---|---|
| `iris_stats.txt` | Descriptive statistics |
| `iris_means.png` | Grouped bar chart: mean ± SD by class |
| `iris_scatter.png` | Scatter plot: petal length vs petal width |
| `iris_logreg.txt` | Logistic regression report with accuracy and confusion matrix |
| `iris_logreg.png` | Decision boundary plot for the test set |
| `iris_scatterplot_withboundaries.png` | Decision boundary plot for the full dataset |
| `iris_report.html` | Self-contained HTML report with embedded images and provenance metadata |

---

## Validation Results

A point-by-point comparison of this repository's HTML report output against the original
reference output is provided in:

- [`docs/pipeline_reproduction_check.md`](docs/pipeline_reproduction_check.md)
- [`docs/VALIDATION.md`](docs/VALIDATION.md)

Summary of findings:

- **All analytical values match exactly**
  - descriptive statistics across all class × variable combinations
  - model accuracy
  - confusion matrix
  - train/test split sizes
  - input file MD5 hash

- **Expected differences are limited to run-specific metadata**
  - run timestamp
  - git commit hash


---

## Scope and Limitations

This is a **specification-driven reproduction check**, not a fully independent statistical
design review.

The analytical methods are reproduced as specified by the original pipeline, including:

- the summary statistics
- the logistic regression formulation
- the train/test split strategy
- the output structure

This repository validates that the implementation faithfully reproduces the specified outputs.
It does not evaluate whether the statistical methods are scientifically optimal for a particular
real-world research question.

Reproducibility is contingent on consistent library versions. Pinned versions are specified in
`requirements.txt`.

---

## Repository Structure

```text
scripts/
  run_analysis.py                         # Entry point; orchestrates the pipeline

src/iris/
  data.py                                 # CSV loading and QC filtering
  stats.py                                # Hand-rolled descriptive statistics
  charts.py                               # Bar chart and scatter plot generation
  model.py                                # Logistic regression and decision boundary plots
  report.py                               # Self-contained HTML report generation

docs/
  spec-iris-analysis-pipeline.md          # Authoritative pipeline specification
  README-methods.md                       # Statistical methods background
  pipeline_reproduction_check.md          # Output comparison against reference
  VALIDATION.md                           # Detailed validation summary

data_derived/
  iris-samples-id-mapped-qc-filtered.csv  # QC-filtered input from original pipeline

outputs/
  iris_stats.txt
  iris_means.png
  iris_scatter.png
  iris_logreg.txt
  iris_logreg.png
  iris_scatterplot_withboundaries.png
  iris_report.html
```

---

## Why This Matters

For AI-assisted and agentic coding workflows, generating code is not enough. Analytical outputs
need to be checked against expected results, especially when the code is produced through a
specification-driven process.

This repository demonstrates one practical validation pattern:

1. define the expected analysis in a specification
2. generate or implement an independent version of the analysis
3. compare the resulting outputs against a reference implementation
4. document exact matches and expected differences

The key result here is that the same analytical outputs were reproduced from a different
implementation, providing evidence that the analysis specification is sufficiently precise and
that the reproduced pipeline is faithful to the original analytical intent.

