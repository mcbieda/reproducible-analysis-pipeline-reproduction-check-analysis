"""Merge iris samples with ID map and QC data, producing filtered output files."""
import csv
import json
import os


def load_csv(path):
    with open(path) as f:
        return list(csv.DictReader(f))


def main():
    os.makedirs("data_derived", exist_ok=True)
    os.makedirs("outputs", exist_ok=True)

    combined = load_csv("data_derived/iris-all-samples.csv")
    id_map = load_csv("data_derived/iris-id-map.csv")
    qc_calls = load_csv("data_derived/iris-qc-calls.csv")

    # --- Step 1: inner join iris-all-samples + iris-id-map on sampleID ---
    combined_ids = set(r["sampleID"] for r in combined)
    map_ids = set(r["sampleID"] for r in id_map)

    only_in_combined = sorted(combined_ids - map_ids)
    only_in_map = sorted(map_ids - combined_ids)
    common_ids = combined_ids & map_ids

    map_lookup = {r["sampleID"]: r["FINAL_ID"] for r in id_map}

    mapped_rows = []
    for row in combined:
        sid = row["sampleID"]
        if sid in map_lookup:
            new_row = dict(row)
            new_row["FINAL_ID"] = map_lookup[sid]
            mapped_rows.append(new_row)

    fieldnames1 = ["sampleID", "sepal_length", "sepal_width", "petal_length", "petal_width", "class", "FINAL_ID"]
    with open("data_derived/iris-samples-id-mapped.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames1)
        writer.writeheader()
        writer.writerows(mapped_rows)

    summary1 = {
        "n_in_combined_only": len(only_in_combined),
        "ids_in_combined_only": only_in_combined,
        "n_in_mapids_only": len(only_in_map),
        "ids_in_mapids_only": only_in_map,
        "n_in_common": len(common_ids),
    }
    with open("outputs/iris-samples-id-mapped-summary.json", "w") as f:
        json.dump(summary1, f, indent=2)

    print(f"iris-samples-id-mapped.csv: {len(mapped_rows)} rows")
    print(f"  {len(only_in_combined)} only in iris-all-samples, "
          f"{len(only_in_map)} only in iris-id-map, "
          f"{len(common_ids)} in common")

    # --- Step 2: inner join iris-samples-id-mapped + iris-qc-calls on FINAL_ID ---
    mapped_final_ids = set(r["FINAL_ID"] for r in mapped_rows)
    qc_final_ids = set(r["FINAL_ID"] for r in qc_calls)

    only_in_mapped = sorted(mapped_final_ids - qc_final_ids)
    only_in_qc = sorted(qc_final_ids - mapped_final_ids)
    common_final = mapped_final_ids & qc_final_ids

    qc_lookup = {r["FINAL_ID"]: r["QC_CALL"] for r in qc_calls}

    qc_filtered_rows = []
    for row in mapped_rows:
        fid = row["FINAL_ID"]
        if fid in qc_lookup:
            new_row = dict(row)
            new_row["QC_CALL"] = qc_lookup[fid]
            qc_filtered_rows.append(new_row)

    fieldnames2 = ["sampleID", "sepal_length", "sepal_width", "petal_length", "petal_width", "class", "FINAL_ID", "QC_CALL"]
    with open("data_derived/iris-samples-id-mapped-qc-filtered.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames2)
        writer.writeheader()
        writer.writerows(qc_filtered_rows)

    summary2 = {
        "n_in_combined_mapids_only": len(only_in_mapped),
        "ids_in_combined_mapids_only": only_in_mapped,
        "n_in_qc_only": len(only_in_qc),
        "ids_in_qc_only": only_in_qc,
        "n_in_common": len(common_final),
    }
    with open("outputs/iris-samples-id-mapped-qc-filtered-summary.json", "w") as f:
        json.dump(summary2, f, indent=2)

    print(f"iris-samples-id-mapped-qc-filtered.csv: {len(qc_filtered_rows)} rows")
    print(f"  {len(only_in_mapped)} only in mapped, "
          f"{len(only_in_qc)} only in QC calls, "
          f"{len(common_final)} in common")


if __name__ == "__main__":
    main()
