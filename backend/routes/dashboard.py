from flask import Blueprint, jsonify, request
from models import datasets_col
from utils.impact_calc import calculate_impact
from utils.cleanup import cleanup_duplicates, suggest_compression

dashboard_bp = Blueprint("dashboard", __name__)

@dashboard_bp.route("/dashboard", methods=["GET"])
def get_dashboard_metrics():
    """
    Fetch overall impact metrics for DDAS dashboard.
    Returns:
        - total datasets
        - duplicates avoided
        - storage saved (GB)
        - cost saved (₹)
        - CO2 reduced (kg)
        - large files suggested for compression
    """
    datasets = list(datasets_col.find({}))

    # Total datasets
    total_datasets = len(datasets)

    # Duplicates avoided
    # We check duplicate_count field if available, else compute from hashes
    seen_hashes = set()
    duplicates_count = 0
    for d in datasets:
        h = d.get("hash")
        if h in seen_hashes:
            duplicates_count += 1
        else:
            seen_hashes.add(h)

    # Total size in GB
    total_size_gb = sum(d.get("size", 0) for d in datasets) / (1024*1024*1024)

    # Impact calculation
    impact = calculate_impact(total_size_gb)

    # Suggest large files for compression
    compression_suggestions = suggest_compression(threshold_mb=50)

    return jsonify({
        "status": "success",
        "total_datasets": total_datasets,
        "duplicates_avoided": duplicates_count,
        "storage_saved_gb": round(impact["storage_saved_gb"], 2),
        "cost_saved_inr": impact["cost_saved_inr"],
        "co2_reduced_kg": impact["co2_reduced_kg"],
        "compression_suggestions": compression_suggestions
    })


@dashboard_bp.route("/dashboard/cleanup", methods=["POST"])
def cleanup_endpoint():
    """
    Cleanup duplicate datasets from storage.
    Request JSON: {"auto_delete": True/False}
    Returns summary of deleted files and remaining duplicates
    """
    auto_delete = request.json.get("auto_delete", False)
    result = cleanup_duplicates(auto_delete=auto_delete)

    # Suggest compression for large files
    compression_suggestions = suggest_compression(threshold_mb=50)
    result["compression_suggestions"] = compression_suggestions

    return jsonify({
        "status": "success",
        "result": result
    })
