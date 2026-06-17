"""Create modified iris files with sample IDs and simulated data."""
import csv
import random
import math
import os

random.seed(42)

DATA_FILE = "data/iris.data"
COLUMNS = ["sepal_length", "sepal_width", "petal_length", "petal_width"]
LETTERS = list("ABCDEF")


def generate_sample_ids(n, used, num_range=(1, 8999)):
    ids = []
    while len(ids) < n:
        letter = random.choice(LETTERS)
        number = random.randint(num_range[0], num_range[1])
        sid = f"{letter}-{number:04d}"
        if sid not in used:
            used.add(sid)
            ids.append(sid)
    return ids


def load_iris(path):
    rows = []
    with open(path) as f:
        for line in f:
            parts = line.strip().split(",")
            if len(parts) == 5:
                rows.append(parts)
    return rows


def class_means(rows):
    classes = sorted(set(r[4] for r in rows))
    means = {}
    for cls in classes:
        cls_rows = [r for r in rows if r[4] == cls]
        means[cls] = {}
        for i, col in enumerate(COLUMNS):
            vals = [float(r[i]) for r in cls_rows]
            means[cls][col] = sum(vals) / len(vals)
    return means


def main():
    os.makedirs("data_derived", exist_ok=True)

    raw = load_iris(DATA_FILE)
    used_ids = set()

    # Generate unique sampleIDs for original 150 samples
    sample_ids = generate_sample_ids(len(raw), used_ids, (1, 8999))

    original_rows = []
    for sid, row in zip(sample_ids, raw):
        original_rows.append({
            "sampleID": sid,
            "sepal_length": row[0],
            "sepal_width": row[1],
            "petal_length": row[2],
            "petal_width": row[3],
            "class": row[4],
        })

    fieldnames = ["sampleID", "sepal_length", "sepal_width", "petal_length", "petal_width", "class"]

    with open("data_derived/iris-original-add-ids.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(original_rows)

    means = class_means(raw)
    classes = sorted(means.keys())

    # Generate simulated data (4 per class, IDs from 9000-9999)
    sim_ids = generate_sample_ids(len(classes) * 4, used_ids, (9000, 9999))
    sim_id_iter = iter(sim_ids)
    sim_rows = []

    for cls in classes:
        for _ in range(4):
            sid = next(sim_id_iter)
            row = {"sampleID": sid, "class": cls}
            for col in COLUMNS:
                val = random.gauss(means[cls][col], 0.2)
                val = round(val, 1)
                if val < 0:
                    val = 0.0
                row[col] = val
            sim_rows.append(row)

    with open("data_derived/iris-simulated-data.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(sim_rows)

    all_rows = original_rows + sim_rows
    with open("data_derived/iris-all-samples.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(all_rows)

    print(f"iris-original-add-ids.csv: {len(original_rows)} rows")
    print(f"iris-simulated-data.csv:   {len(sim_rows)} rows")
    print(f"iris-all-samples.csv:      {len(all_rows)} rows")


if __name__ == "__main__":
    main()
