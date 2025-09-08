from flask import Blueprint, jsonify
from models import datasets_col

datasets_bp = Blueprint("datasets", __name__)

@datasets_bp.route("/datasets", methods=["GET"])
def get_datasets():
    datasets = list(datasets_col.find({}, {"_id": 0}))
    return jsonify({
        "status": "success",
        "data": datasets
    })
