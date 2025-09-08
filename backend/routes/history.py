from flask import Blueprint, jsonify, request
from models import history_col

history_bp = Blueprint("history", __name__)

@history_bp.route("/history", methods=["GET"])
def get_history():
    user = request.args.get("user", "anonymous")
    records = list(history_col.find({"user": user}, {"_id":0}))
    return jsonify({"status":"success","history":records})
