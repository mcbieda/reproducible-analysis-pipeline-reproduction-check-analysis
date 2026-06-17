"""HTML report generation for the iris analysis."""
import base64
import math
import re

COLUMNS = ["sepal_length", "sepal_width", "petal_length", "petal_width"]


def _mean(xs):
    return sum(xs) / len(xs)


def _median(xs):
    s = sorted(xs)
    n = len(s)
    mid = n // 2
    if n % 2 == 1:
        return s[mid]
    return (s[mid - 1] + s[mid]) / 2


def _sd(xs):
    m = _mean(xs)
    n = len(xs)
    return math.sqrt(sum((x - m) ** 2 for x in xs) / (n - 1))


def _encode_image(path):
    with open(path, "rb") as f:
        data = base64.b64encode(f.read()).decode("ascii")
    return f"data:image/png;base64,{data}"


def _parse_lr_report(text):
    """Extract accuracies and confusion matrix rows from the text report."""
    test_acc = re.search(r"Accuracy \(test set\):\s+([\d.]+)", text)
    full_acc = re.search(r"Accuracy \(full dataset\):\s+([\d.]+)", text)
    test_acc = float(test_acc.group(1)) if test_acc else 0.0
    full_acc = float(full_acc.group(1)) if full_acc else 0.0

    cm_start = text.find("Confusion matrix:")
    cm_section = text[cm_start:].strip().split("\n")[1:]  # drop "Confusion matrix:" line
    col_names = cm_section[0].split()
    rows = []
    for line in cm_section[1:]:
        parts = line.split()
        if len(parts) >= len(col_names) + 1:
            row_name = parts[0]
            values = [int(v) for v in parts[1: len(col_names) + 1]]
            rows.append((row_name, values))

    return test_acc, full_acc, col_names, rows


def build_report(data, lr_report_text, chart_path, scatter_path, lr_plot_path,
                 lr_scatter_path, input_file="", md5="", timestamp="",
                 git_commit="", pipeline_counts=None):

    test_acc, full_acc, cm_cols, cm_rows = _parse_lr_report(lr_report_text)

    chart_uri = _encode_image(chart_path)
    scatter_uri = _encode_image(scatter_path)
    lr_plot_uri = _encode_image(lr_plot_path)
    lr_scatter_uri = _encode_image(lr_scatter_path)

    # Descriptive stats table
    stats_rows_html = []
    for cls in sorted(data.keys()):
        for col in COLUMNS:
            xs = data[cls][col]
            stats_rows_html.append(
                f"<tr><td>{cls}</td><td>{col}</td>"
                f"<td>{_mean(xs):.4f}</td><td>{_median(xs):.4f}</td><td>{_sd(xs):.4f}</td></tr>"
            )
    stats_table_body = "\n    ".join(stats_rows_html)

    total_samples = sum(len(data[cls]["sepal_length"]) for cls in data)
    n_classes = len(data)

    prov_rows = (
        f"<tr><td>Input file</td><td>{input_file}</td></tr>\n"
        f"    <tr><td>MD5</td><td>{md5}</td></tr>\n"
        f"    <tr><td>Run date/time</td><td>{timestamp}</td></tr>\n"
        f"    <tr><td>Git commit</td><td>{git_commit}</td></tr>"
    )

    pipeline_html = ""
    if pipeline_counts is not None:
        pipeline_html = f"""
  <h2>Pipeline Sample Counts</h2>
  <table>
    <tr><th>Stage</th><th>File</th><th>Samples</th></tr>
    <tr><td>Starting samples</td><td>iris-all-samples.csv</td><td>{pipeline_counts["all_samples"]}</td></tr>
    <tr><td>After ID mapping</td><td>iris-samples-id-mapped.csv</td><td>{pipeline_counts["after_id_mapping"]}</td></tr>
    <tr><td>After QC join</td><td>iris-samples-id-mapped-qc-filtered.csv</td><td>{pipeline_counts["after_qc_join"]}</td></tr>
    <tr><td>After QC PASS filter</td><td>(used in analysis)</td><td>{pipeline_counts["after_qc_pass"]}</td></tr>
  </table>
"""

    cm_header_html = "".join(f"<th>{c}</th>" for c in cm_cols)
    cm_body_html = ""
    for row_name, values in cm_rows:
        cm_body_html += (
            f"<tr><td><strong>{row_name}</strong></td>"
            + "".join(f"<td>{v}</td>" for v in values)
            + "</tr>\n    "
        )

    scatter_caption = (
        f"Scatter plot of {total_samples} samples (petal length vs petal width). "
        "Iris-setosa is clearly linearly separable from the other two species."
    )

    css = """
    body { font-family: Arial, sans-serif; max-width: 1100px; margin: 40px auto; padding: 0 24px; color: #222; line-height: 1.5; }
    h1 { border-bottom: 2px solid #333; padding-bottom: 8px; }
    h2 { margin-top: 2em; border-bottom: 1px solid #ccc; padding-bottom: 4px; }
    h3 { margin-top: 1.5em; }
    table { border-collapse: collapse; margin: 1em 0; font-size: 0.95em; }
    th, td { border: 1px solid #ccc; padding: 6px 14px; text-align: left; }
    th { background: #f0f0f0; }
    img { max-width: 100%; border: 1px solid #ddd; display: block; margin: 1em 0; }
    figcaption { font-size: 0.9em; color: #555; margin-top: 0.3em; }
    figure { margin: 0; }
    """

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Modified Iris Dataset Analysis</title>
  <style>{css}</style>
</head>
<body>
  <h1>Modified Iris Dataset Analysis</h1>

  <p>
    This report presents an analysis of a synthetic dataset partially derived from Fisher's classic
    Iris dataset. The original 150 samples had sample IDs added, and a set of simulated samples was
    generated using per-class feature means with added noise. An ID mapping step assigned final
    identifiers (FINAL_ID), followed by a QC filtering step that merged QC call information and
    retained only samples with a PASS call. These steps reflect a typical scientific analysis
    pipeline involving data harmonization and quality control before downstream analysis.
  </p>

  <h2>Provenance</h2>
  <table>
    <tr><th>Field</th><th>Value</th></tr>
    {prov_rows}
  </table>
{pipeline_html}
  <h2>Analysis Dataset</h2>
  <p>
    The analysis used <strong>{total_samples}</strong> samples across
    <strong>{n_classes}</strong> classes.
  </p>

  <h2>Descriptive Statistics</h2>
  <table>
    <tr><th>Class</th><th>Variable</th><th>Mean</th><th>Median</th><th>SD</th></tr>
    {stats_table_body}
  </table>

  <h2>Mean ± SD by Measurement and Class</h2>
  <figure>
    <img src="{chart_uri}" alt="Mean ± SD bar chart">
    <figcaption>Error bars show ±1 SD. Petal dimensions show the clearest separation between species.</figcaption>
  </figure>

  <h2>Petal Length vs Petal Width</h2>
  <figure>
    <img src="{scatter_uri}" alt="Petal scatter plot">
    <figcaption>{scatter_caption}</figcaption>
  </figure>

  <h2>Logistic Regression Model</h2>
  <p>
    A multinomial logistic regression model was trained using petal length and petal width as
    features. The dataset was split 80/20 into training and test sets using stratified sampling
    (random_state=42). The model was fit with <code>max_iter=200</code>.
  </p>
  <p>
    <strong>Test-set accuracy: {test_acc:.4f}</strong><br>
    <strong>Full-dataset accuracy: {full_acc:.4f}</strong>
  </p>

  <h3>Confusion Matrix (test set)</h3>
  <table>
    <tr><th></th>{cm_header_html}</tr>
    {cm_body_html}
  </table>

  <h2>Decision Boundary — Test Set</h2>
  <figure>
    <img src="{lr_plot_uri}" alt="Decision boundary (test set)">
    <figcaption>Decision boundary of the logistic regression model, showing test-set samples only.</figcaption>
  </figure>

  <h2>Decision Boundary — All Data</h2>
  <figure>
    <img src="{lr_scatter_uri}" alt="Decision boundary (all data)">
    <figcaption>Decision boundary of the logistic regression model, showing all samples.</figcaption>
  </figure>

</body>
</html>"""

    return html
