# Pipeline Reproduction Check

Comparison of text values in `outputs/iris_report.html` (this repo) against
`~/reproducible-analysis-pipeline/outputs/iris_report.html`. Images were ignored.

---

## Values that match exactly

| Field | Value |
|---|---|
| Input file | `data_derived/iris-samples-id-mapped-qc-filtered.csv` |
| MD5 | `d688861e809943720fa42db988fb407e` |
| Sample count | 136 samples, 3 classes |
| All 12 descriptive stats | Mean, median, SD identical for all 3 classes × 4 measurements |
| Test-set accuracy | 0.9643 |
| Full-dataset accuracy | 0.9706 |
| Train/test split | 108 train, 28 test |
| Confusion matrix | Identical (1 versicolor → virginica misclassification) |

---

## Values that differ

| Field | This repo | Other repo |
|---|---|---|
| Run date/time | 2026-06-17 11:54:12 | 2026-06-01 17:58:46 |
| Git commit | `28d43b7...` | `b0b33d5...` |

---

## Structural differences (not data values)

The other repo's report also includes a **Pipeline Sample Counts** table (162 → 156 → 152 → 136)
that this repo no longer generates, since stages 1–3 were removed. All analysis numbers are identical.
