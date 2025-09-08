import os
from models import datasets_col
from config import Config

def find_duplicates():
    """
    Find duplicate datasets by hash in MongoDB.
    Returns a list of duplicates (excluding the first copy).
    """
    duplicates = []
    all_datasets = list(datasets_col.find({}))
    seen_hashes = {}

    for dataset in all_datasets:
        h = dataset["hash"]
        if h in seen_hashes:
            duplicates.append(dataset)
        else:
            seen_hashes[h] = dataset["dataset_name"]
    return duplicates

def cleanup_duplicates(auto_delete=False):
    """
    Detect duplicates in storage.
    If auto_delete=True, delete duplicates from disk and MongoDB.
    Returns a summary dict.
    """
    duplicates = find_duplicates()
    deleted_files = []

    for dup in duplicates:
        file_path = os.path.join(Config.UPLOAD_FOLDER, dup["dataset_name"])
        if auto_delete and os.path.exists(file_path):
            os.remove(file_path)
            datasets_col.delete_one({"hash": dup["hash"], "dataset_name": dup["dataset_name"]})
            deleted_files.append(dup["dataset_name"])

    summary = {
        "total_duplicates": len(duplicates),
        "deleted_files": deleted_files,
        "remaining_duplicates": len(duplicates) - len(deleted_files)
    }
    return summary

def suggest_compression(threshold_mb=50):
    """
    Suggest datasets for compression based on size threshold.
    Returns a list of large files.
    """
    large_files = []
    for dataset in datasets_col.find({}):
        size_mb = dataset["size"] / (1024*1024)
        if size_mb >= threshold_mb:
            large_files.append({"dataset_name": dataset["dataset_name"], "size_mb": round(size_mb,2)})
    return large_files

# Example usage:
if __name__ == "__main__":
    print("Finding duplicates...")
    print(find_duplicates())

    print("Cleanup duplicates (auto_delete=True)...")
    print(cleanup_duplicates(auto_delete=True))

    print("Suggest compression for large files...")
    print(suggest_compression(threshold_mb=50))
