from flask import Blueprint, request, jsonify
from app import db
from app.models import Patient
import logging

logger = logging.getLogger(__name__)
patients_bp = Blueprint("patients", __name__)


@patients_bp.route("/patients", methods=["POST"])
def create_patient():
    data = request.get_json()

    if not data or not data.get("full_name") or not data.get("email"):
        logger.warning("Create patient failed: missing full_name or email")
        return jsonify({"error": "full_name and email are required"}), 400

    try:
        patient = Patient(
            full_name=data["full_name"],
            email=data["email"],
            phone=data.get("phone"),
        )
        db.session.add(patient)
        db.session.commit()

        return jsonify({
            "id": patient.id,
            "full_name": patient.full_name,
            "email": patient.email
        }), 201

    except Exception as e:
        db.session.rollback()
        logger.error(f"Create patient error: {e}")
        return jsonify({"error": "Database error"}), 500


@patients_bp.route("/patients", methods=["GET"])
def list_patients():
    patients = Patient.query.all()
    return jsonify([
        {
            "id": p.id,
            "full_name": p.full_name,
            "email": p.email,
            "phone": p.phone
        }
        for p in patients
    ]), 200


@patients_bp.route("/patients/<int:patient_id>", methods=["GET"])
def get_patient(patient_id):
    patient = Patient.query.get(patient_id)

    if not patient:
        return jsonify({"error": "Patient not found"}), 404

    return jsonify({
        "id": patient.id,
        "full_name": patient.full_name,
        "email": patient.email,
        "phone": patient.phone
    }), 200
