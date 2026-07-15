import os
import shutil
import uuid
from collections import Counter

def characterize_dataset(dataset_dir):
    """
    V1 Dataset Characterization
    - Counts images
    - Counts classes (folder-based)
    - Computes class imbalance
    - Auto-deletes dataset after extraction
    """

    # ---------------------------
    # 1. Generate dataset ID
    # ---------------------------
    dataset_id = str(uuid.uuid4())

    # ---------------------------
    # 2. Count images per class
    # ---------------------------
    class_counts = {}
    total_images = 0

    for root, dirs, files in os.walk(dataset_dir):
        if files:
            class_name = os.path.basename(root)
            image_files = [
                f for f in files
                if f.lower().endswith((".jpg", ".jpeg", ".png"))
            ]
            if image_files:
                class_counts[class_name] = len(image_files)
                total_images += len(image_files)

    num_classes = len(class_counts)

    if num_classes == 0 or total_images == 0:
        raise ValueError("No images found in dataset")

    # ---------------------------
    # 3. Compute imbalance metrics
    # ---------------------------
    counts = list(class_counts.values())
    max_class = max(counts)
    min_class = min(counts)

    imbalance_ratio = round(max_class / min_class, 4) if min_class > 0 else 0
    avg_samples_per_class = round(total_images / num_classes, 4)

    # ---------------------------
    # 4. Build feature vector
    # ---------------------------
    features = {
        "dataset_id": dataset_id,
        "num_samples": total_images,
        "num_classes": num_classes,
        "avg_samples_per_class": avg_samples_per_class,
        "imbalance_ratio": imbalance_ratio
    }

    # ---------------------------
    # 5. Auto-delete dataset
    # ---------------------------
    shutil.rmtree(dataset_dir, ignore_errors=True)

    return features
