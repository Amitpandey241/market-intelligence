from flask import Blueprint, jsonify
from app.analysis.signal_reader import read_latest_signal

api_bp = Blueprint("api", __name__)

@api_bp.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "running"})

@api_bp.route("/signal", methods=["GET"])
def signal():
    return jsonify(read_latest_signal())
