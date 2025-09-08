from flask import Blueprint, request, jsonify, send_from_directory
from models import datasets_col
from config import Config

download_bp = Blueprint("download", __name__)

@download_bp.route("/download", methods=["GET"])
def download_dataset():
    dataset_name = request.args.get("name")
    if not dataset_name:
        return jsonify({"status":"error","message":"Dataset name required"}), 400

    dataset = datasets_col.find_one({"dataset_name": dataset_name})
    if not dataset:
        return jsonify({"status":"error","message":"Dataset not found"}), 404

    return send_from_directory(Config.UPLOAD_FOLDER, dataset_name, as_attachment=True)
