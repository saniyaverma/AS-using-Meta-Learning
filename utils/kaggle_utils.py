import os
from zipfile import ZipFile

def download_kaggle_dataset(kaggle_id, target_dir):
    os.makedirs(target_dir, exist_ok=True)

    # Download dataset
    command = f"kaggle datasets download -d {kaggle_id} -p {target_dir}"
    os.system(command)

    # Find zip file
    zip_files = [f for f in os.listdir(target_dir) if f.endswith(".zip")]
    if not zip_files:
        raise RuntimeError("No zip file found after Kaggle download")

    zip_path = os.path.join(target_dir, zip_files[0])

    # Extract zip
    with ZipFile(zip_path, "r") as zip_ref:
        zip_ref.extractall(target_dir)

    # Delete zip
    os.remove(zip_path)
