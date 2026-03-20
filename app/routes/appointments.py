from flask import Blueprint, request, jsonify
from app import db
from app.models import Appointment, Patient, Doctor
from datetime import datetime
import logging

logger = logging.getLogger(__name__)
appointments_bp = Blueprint("appointments", __name__)


@appointments_bp.route("/appointments", methods=["POST"])
def create_appointment():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Request body is required"}), 400

    required = ["patient_id", "doctor_id", "scheduled_time"]
    if not all(field in data for field in required):
        return jsonify({"error": "Missing required fields"}), 400

    patient = Patient.query.get(data["patient_id"])
    doctor = Doctor.query.get(data["doctor_id"])

    if not patient:
        return jsonify({"error": "Patient not found"}), 404

    if not doctor:
        return jsonify({"error": "Doctor not found"}), 404

    try:
        appt = Appointment(
            patient_id=data["patient_id"],
            doctor_id=data["doctor_id"],
            scheduled_time=datetime.fromisoformat(data["scheduled_time"]),
            notes=data.get("notes", "")
        )
        db.session.add(appt)
        db.session.commit()

        return jsonify({
            "id": appt.id,
            "status": appt.status
        }), 201

    except Exception as e:
        db.session.rollback()
        logger.error(f"Create appointment error: {e}")
        return jsonify({"error": "Database or datetime error"}), 500


@appointments_bp.route("/appointments", methods=["GET"])
def list_appointments():
    appts = Appointment.query.all()
    return jsonify([
        {
            "id": a.id,
            "patient_id": a.patient_id,
            "doctor_id": a.doctor_id,
            "scheduled_time": a.scheduled_time.isoformat(),
            "status": a.status
        }
        for a in appts
    ]), 200


@appointments_bp.route("/appointments/<int:appt_id>", methods=["GET"])
def get_appointment(appt_id):
    appt = Appointment.query.get(appt_id)

    if not appt:
        return jsonify({"error": "Appointment not found"}), 404

    return jsonify({
        "id": appt.id,
        "patient_id": appt.patient_id,
        "doctor_id": appt.doctor_id,
        "scheduled_time": appt.scheduled_time.isoformat(),
        "status": appt.status
    }), 200


@appointments_bp.route("/appointments/<int:appt_id>/status", methods=["PATCH"])
def update_status(appt_id):
    data = request.get_json()

    if not data or "status" not in data:
        return jsonify({"error": "status is required"}), 400

    appt = Appointment.query.get(appt_id)
    if not appt:
        return jsonify({"error": "Appointment not found"}), 404

    valid = ["scheduled", "completed", "cancelled"]
    if data["status"] not in valid:
        return jsonify({"error": f"Status must be one of {valid}"}), 400

    appt.status = data["status"]
    db.session.commit()

    return jsonify({
        "id": appt.id,
        "status": appt.status
    }), 200
