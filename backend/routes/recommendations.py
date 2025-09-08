from flask import Blueprint, jsonify, request

recommendations_bp = Blueprint("recommendations", __name__)

@recommendations_bp.route("/recommendations", methods=["GET"])
def get_recommendations():
    dataset_name = request.args.get("name", "")
    # Dummy recommendation logic
    recommendations = [
        dataset_name + " 2021",
        "Related Dataset: Temperature + Rainfall"
    ]
    return jsonify({"status":"success","recommendations":recommendations})
