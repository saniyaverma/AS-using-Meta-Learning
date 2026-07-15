import os
import csv

def append_algorithm_results(csv_path, rows):
    """
    rows: list of dicts
    Each dict = {dataset_id, algorithm, accuracy, rank}
    """
    file_exists = os.path.isfile(csv_path)

    with open(csv_path, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["dataset_id", "algorithm", "accuracy", "rank"]
        )

        if not file_exists:
            writer.writeheader()

        for row in rows:
            writer.writerow(row)
