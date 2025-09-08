from flask import Flask, jsonify
from flask_cors import CORS
from routes.upload import upload_bp
from routes.download import download_bp
from routes.history import history_bp
from routes.dashboard import dashboard_bp
from routes.recommendations import recommendations_bp
from routes.datasets import datasets_bp   # ✅ New datasets route
from socket_events import init_socketio, socketio

app = Flask(__name__)
CORS(app)

# Register routes with /api prefix
app.register_blueprint(upload_bp, url_prefix="/api")
app.register_blueprint(download_bp, url_prefix="/api")
app.register_blueprint(history_bp, url_prefix="/api")
app.register_blueprint(dashboard_bp, url_prefix="/api")
app.register_blueprint(recommendations_bp, url_prefix="/api")
app.register_blueprint(datasets_bp, url_prefix="/api")  # ✅ datasets

# Health check route (for testing backend quickly)
@app.route("/api/health", methods=["GET"])
def health_check():
    return jsonify({"status": "ok", "message": "Backend is running"}), 200

# Initialize Socket.IO
init_socketio(app)

if __name__ == "__main__":
    socketio.run(app, host="0.0.0.0", port=5000, debug=True)
