"""Create simulated ID map and QC files for the iris pipeline."""
import csv
import random
import os

random.seed(42)

LETTERS = list("ABCDEF")


def load_sample_ids(path):
    with open(path) as f:
        reader = csv.DictReader(f)
        return [row["sampleID"] for row in reader]


def generate_final_ids(n, used):
    ids = []
    while len(ids) < n:
        number = random.randint(1, 899)
        fid = f"FINAL-{number:03d}"
        if fid not in used:
            used.add(fid)
            ids.append(fid)
    return ids


def generate_sample_ids(n, used):
    ids = []
    while len(ids) < n:
        letter = random.choice(LETTERS)
        number = random.randint(1, 8999)
        sid = f"{letter}-{number:04d}"
        if sid not in used:
            used.add(sid)
            ids.append(sid)
    return ids


def main():
    os.makedirs("data_derived", exist_ok=True)

    all_sample_ids = load_sample_ids("data_derived/iris-all-samples.csv")
    existing_sample_ids = set(all_sample_ids)

    # Randomly eliminate 6 entries from the full list
    selected_ids = all_sample_ids.copy()
    eliminated = random.sample(selected_ids, 6)
    for eid in eliminated:
        selected_ids.remove(eid)

    # Assign FINAL_IDs to selected real entries
    used_final_ids = set()
    final_ids = generate_final_ids(len(selected_ids), used_final_ids)

    # Generate 8 extra rows with simulated sampleIDs and FINAL_IDs
    sim_sample_ids = generate_sample_ids(8, existing_sample_ids)
    sim_final_ids = generate_final_ids(8, used_final_ids)

    map_rows = []
    for sid, fid in zip(selected_ids, final_ids):
        map_rows.append({"sampleID": sid, "FINAL_ID": fid})
    for sid, fid in zip(sim_sample_ids, sim_final_ids):
        map_rows.append({"sampleID": sid, "FINAL_ID": fid})

    with open("data_derived/iris-id-map.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["sampleID", "FINAL_ID"])
        writer.writeheader()
        writer.writerows(map_rows)

    # Build iris-qc-calls.csv
    all_final_ids = [r["FINAL_ID"] for r in map_rows]
    used_final_ids_qc = set(all_final_ids)

    # Eliminate 4 randomly from the map file's FINAL_IDs
    qc_final_ids = all_final_ids.copy()
    eliminated_qc = random.sample(qc_final_ids, 4)
    for eid in eliminated_qc:
        qc_final_ids.remove(eid)

    # Add 6 new unique FINAL_IDs
    new_final_ids = generate_final_ids(6, used_final_ids_qc)
    qc_final_ids.extend(new_final_ids)

    qc_rows = []
    for fid in qc_final_ids:
        call = "FAIL" if random.random() < 0.1 else "PASS"
        qc_rows.append({"FINAL_ID": fid, "QC_CALL": call})

    with open("data_derived/iris-qc-calls.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["FINAL_ID", "QC_CALL"])
        writer.writeheader()
        writer.writerows(qc_rows)

    print(f"iris-id-map.csv:   {len(map_rows)} rows")
    print(f"iris-qc-calls.csv: {len(qc_rows)} rows")


if __name__ == "__main__":
    main()
