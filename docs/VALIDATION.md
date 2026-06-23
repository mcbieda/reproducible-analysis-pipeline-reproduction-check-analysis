# Validation

## Purpose

This document summarizes the reproduction check for this companion repository. The goal was to reproduce the analysis outputs from the original `reproducible-analysis-pipeline` repository and compare the regenerated results against the reference report.

This validation focuses on the analysis values in `outputs/iris_report.html`. Embedded images were not compared in this check.

## Comparison target

The reproduced report from this repository was compared against the reference output from:

[mcbieda/reproducible-analysis-pipeline](https://github.com/mcbieda/reproducible-analysis-pipeline) — `outputs/iris_report.html`

## Values that match exactly

| Field | Value |
|---|---|
| Input file | `data_derived/iris-samples-id-mapped-qc-filtered.csv` |
| MD5 | `d688861e809943720fa42db988fb407e` |
| Sample count | 136 samples, 3 classes |
| All 12 descriptive stats | Mean, median, SD identical for all 3 classes × 4 measurements (see [pipeline_reproduction_check.md](pipeline_reproduction_check.md)) |
| Test-set accuracy | 0.9643 |
| Full-dataset accuracy | 0.9706 |
| Train/test split | 108 train, 28 test |
| Confusion matrix | Identical; one versicolor sample classified as virginica |

## Expected differences

| Field | This repo | Original repo |
|---|---|---|
| Run date/time | 2026-06-17 11:54:12 | 2026-06-01 17:58:46 |
| Git commit | `28d43b7...` | `b0b33d5...` |

These differences are expected because the reports were generated in different repositories at different times.

## Structural differences

The original repository's report includes a **Pipeline Sample Counts** table showing the upstream sample-processing stages:

`162 → 156 → 152 → 136`

This companion reproduction repository does not regenerate that table because the earlier upstream data-preparation stages were removed from the reproduction scope. The analysis dataset and downstream analysis values are identical.

## Scope and limitations

This validation supports reproducibility of the specified downstream analysis workflow and report values for the included iris-derived dataset.

It does not claim:

- full independent statistical design review
- validation of every possible environment
- image-level comparison of generated figures
- reproduction of all upstream data-preparation stages

## Conclusion

The reproduced analysis matches the reference analysis for the checked downstream data values, descriptive statistics, model results, train/test split, and confusion matrix. The observed differences are limited to expected provenance fields and a known structural difference in upstream sample-count reporting.
