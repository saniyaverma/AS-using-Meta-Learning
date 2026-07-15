from flask import Flask, render_template, request
import os

from utils.kaggle_utils import download_kaggle_dataset
from ml.characterize import characterize_dataset
from utils.csv_utils import append_row
from utils.results_utils import append_algorithm_results


app = Flask(__name__)

@app.route("/submit", methods=["GET", "POST"])
def submit_results():
    if request.method == "POST":
        dataset_id = request.form.get("dataset_id")

        algorithms = ["SVM", "KNN", "RF", "NB", "DT", "LR", "BN", "KMC"]
        accuracies = {}

        for algo in algorithms:
            val = request.form.get(algo)
            if val:
                accuracies[algo] = float(val)

        # ---- derive ranks (higher accuracy = better rank)
        sorted_algos = sorted(
            accuracies.items(),
            key=lambda x: x[1],
            reverse=True
        )

        rows = []
        for rank, (algo, acc) in enumerate(sorted_algos, start=1):
            rows.append({
                "dataset_id": dataset_id,
                "algorithm": algo,
                "accuracy": acc,
                "rank": rank
            })

        append_algorithm_results("data/algorithm_results.csv", rows)

        return "Results submitted successfully!"

    return render_template("submit_results.html")

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        kaggle_id = request.form.get("kaggle_id")

        # Create temp directory
        safe_name = kaggle_id.replace("/", "_")
        temp_dir = f"data/temp_datasets/{safe_name}"
        os.makedirs(temp_dir, exist_ok=True)

        # Downloading the dataset
        print("Downloading dataset...")
        download_kaggle_dataset(kaggle_id, temp_dir)

        # Characterize dataset (AUTO-DELETES INSIDE FUNCTION)
        print("Characterizing dataset...")
        features = characterize_dataset(temp_dir)

        # Save dataset features
        append_row("data/dataset_features.csv", features)

        print("Dataset processed and deleted.")

        return render_template(
            "result.html",
            dataset_id=features["dataset_id"],
            features=features
        )

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
