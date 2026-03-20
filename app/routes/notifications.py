from flask import Blueprint, request, jsonify
from app import db
from app.models import Notification, Appointment
from datetime import datetime
import random
import logging

logger = logging.getLogger(__name__)
notifications_bp = Blueprint("notifications", __name__)


@notifications_bp.route("/notifications/send", methods=["POST"])
def send_notification():
    data = request.get_json()

    if not data or "appointment_id" not in data:
        return jsonify({"error": "appointment_id is required"}), 400

    appt_id = data.get("appointment_id")
    fail_rate = float(data.get("fail_rate", 0.0))

    appt = Appointment.query.get(appt_id)
    if not appt:
        return jsonify({"error": "Appointment not found"}), 404

    notif = Notification(appointment_id=appt_id)
    db.session.add(notif)

    if random.random() < fail_rate:
        notif.status = "failed"
        notif.error_message = "Simulated notification failure for practice"
        db.session.commit()
        logger.error(f"Notification failed for appointment {appt_id}")
        return jsonify({
            "status": "failed",
            "message": "Notification failed"
        }), 500

    notif.status = "sent"
    notif.sent_at = datetime.utcnow()
    db.session.commit()

    return jsonify({
        "status": "sent",
        "notification_id": notif.id
    }), 200
