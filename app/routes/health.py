from flask import Blueprint, jsonify
from app import db
import logging
import time

logger = logging.getLogger(__name__)
health_bp = Blueprint("health", __name__)


@health_bp.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "service": "healthcare-app"}), 200


@health_bp.route("/ready", methods=["GET"])
def ready():
    try:
        db.session.execute(db.text("SELECT 1"))
        return jsonify({"status": "ready", "database": "connected"}), 200
    except Exception as e:
        logger.error(f"Readiness check failed: {e}")
        return jsonify({
            "status": "not ready",
            "database": "disconnected",
            "error": str(e)
        }), 503


@health_bp.route("/live", methods=["GET"])
def live():
    return jsonify({"status": "alive", "timestamp": time.time()}), 200
