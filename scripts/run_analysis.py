"""Orchestration script for the iris analysis pipeline."""
import sys
import os
import csv
import hashlib
import subprocess
from datetime import datetime

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))

from iris import data as iris_data
from iris import stats as iris_stats
from iris import charts as iris_charts
from iris import model as iris_model
from iris import report as iris_report


def md5_file(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def count_csv_rows(path):
    with open(path) as f:
        reader = csv.DictReader(f)
        return sum(1 for _ in reader)


def get_git_commit():
    try:
        result = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            capture_output=True, text=True, check=True
        )
        return result.stdout.strip()
    except Exception:
        return "unavailable"


def main():
    input_path = sys.argv[1] if len(sys.argv) > 1 else "data_derived/iris-samples-id-mapped-qc-filtered.csv"

    os.makedirs("outputs", exist_ok=True)

    # 1. Load data
    if input_path.endswith(".csv"):
        data = iris_data.load_data_csv(input_path)
    else:
        data = iris_data.load_data(input_path)

    # 2. Pipeline counts
    count_files = {
        "all_samples":      "data_derived/iris-all-samples.csv",
        "after_id_mapping": "data_derived/iris-samples-id-mapped.csv",
        "after_qc_join":    "data_derived/iris-samples-id-mapped-qc-filtered.csv",
    }
    pipeline_counts = {}
    try:
        for key, path in count_files.items():
            pipeline_counts[key] = count_csv_rows(path)
    except FileNotFoundError:
        pipeline_counts = None

    if pipeline_counts is not None:
        pipeline_counts["after_qc_pass"] = sum(
            len(data[cls]["sepal_length"]) for cls in data
        )

    # Provenance
    file_md5 = md5_file(input_path)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    git_commit = get_git_commit()

    # 3. Descriptive stats
    stats_text = iris_stats.format_stats(data)
    print(stats_text)
    with open("outputs/iris_stats.txt", "w") as f:
        f.write(stats_text)

    # 4. Bar chart
    iris_charts.save_chart(data, "outputs/iris_means.png")
    print("Saved outputs/iris_means.png")

    # 5. Scatter plot
    iris_charts.save_scatter(data, "outputs/iris_scatter.png")
    print("Saved outputs/iris_scatter.png")

    # 6. Logistic regression
    lr_text = iris_model.run_logistic_regression(
        data,
        report_path="outputs/iris_logreg.txt",
        plot_path="outputs/iris_logreg.png",
        scatter_path="outputs/iris_scatterplot_withboundaries.png",
    )
    print(lr_text)
    print("Saved outputs/iris_logreg.txt, iris_logreg.png, iris_scatterplot_withboundaries.png")

    # 7. HTML report
    html = iris_report.build_report(
        data=data,
        lr_report_text=lr_text,
        chart_path="outputs/iris_means.png",
        scatter_path="outputs/iris_scatter.png",
        lr_plot_path="outputs/iris_logreg.png",
        lr_scatter_path="outputs/iris_scatterplot_withboundaries.png",
        input_file=input_path,
        md5=file_md5,
        timestamp=timestamp,
        git_commit=git_commit,
        pipeline_counts=pipeline_counts,
    )
    with open("outputs/iris_report.html", "w") as f:
        f.write(html)
    print("Saved outputs/iris_report.html")


if __name__ == "__main__":
    main()
