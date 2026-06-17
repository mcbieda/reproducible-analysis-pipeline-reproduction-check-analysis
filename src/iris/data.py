"""Data loading utilities for the iris analysis pipeline."""
import csv
from collections import defaultdict

COLUMNS = ["sepal_length", "sepal_width", "petal_length", "petal_width"]


def _make_data():
    return defaultdict(lambda: defaultdict(list))


def load_data(path):
    """Load iris.data format (no header, 4 floats + class string)."""
    data = _make_data()
    with open(path) as f:
        for line in f:
            parts = line.strip().split(",")
            if len(parts) != 5:
                continue
            cls = parts[4]
            for i, col in enumerate(COLUMNS):
                data[cls][col].append(float(parts[i]))
    return data


def load_data_csv(path):
    """Load a CSV with header; filter to QC_CALL == PASS if column present."""
    data = _make_data()
    with open(path) as f:
        reader = csv.DictReader(f)
        has_qc = "QC_CALL" in (reader.fieldnames or [])
        for row in reader:
            if has_qc and row.get("QC_CALL") != "PASS":
                continue
            cls = row["class"]
            for col in COLUMNS:
                data[cls][col].append(float(row[col]))
    return data
