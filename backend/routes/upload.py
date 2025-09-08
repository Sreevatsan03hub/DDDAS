from flask import Blueprint, request, jsonify
from werkzeug.utils import secure_filename
import os
from datetime import datetime
from models import datasets_col, history_col
from utils.hash_utils import compute_sha256
from config import Config
from socket_events import socketio

upload_bp = Blueprint("upload", __name__)
os.makedirs(Config.UPLOAD_FOLDER, exist_ok=True)

@upload_bp.route("/upload", methods=["POST"])
def upload_dataset():
    file = request.files.get("file")
    user = request.form.get("user", "anonymous")

    if not file:
        return jsonify({"status":"error","message":"No file provided"}), 400

    filename = secure_filename(file.filename)
    file_path = os.path.join(Config.UPLOAD_FOLDER, filename)
    file.save(file_path)

    file_hash = compute_sha256(file_path)

    # Check duplicates
    existing = datasets_col.find_one({"hash": file_hash})
    if existing:
        socketio.emit("alert", {"message": f"Duplicate detected: {existing['dataset_name']}"})
        return jsonify({"status":"duplicate","message":f"This dataset already exists as {existing['dataset_name']}"})

    # Store dataset metadata
    datasets_col.insert_one({
        "dataset_name": filename,
        "hash": file_hash,
        "size": os.path.getsize(file_path),
        "uploaded_by": user,
        "timestamp": datetime.utcnow()
    })

    # Record in download history
    history_col.insert_one({
        "user": user,
        "dataset_name": filename,
        "hash": file_hash,
        "size": os.path.getsize(file_path),
        "timestamp": datetime.utcnow()
    })

    return jsonify({"status":"success","message":f"{filename} uploaded successfully"})
