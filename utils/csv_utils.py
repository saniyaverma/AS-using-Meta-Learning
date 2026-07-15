import os
import csv

def append_row(csv_path, row_dict):
    file_exists = os.path.isfile(csv_path)
    with open(csv_path, mode='a', newline='', encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=row_dict.keys())
        if not file_exists:
            writer.writeheader()
        writer.writerow(row_dict)