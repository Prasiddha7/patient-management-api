from flask import Blueprint, request
from flask_restx import Api, Resource, fields
from app import db
from app.models.patient import Patient, PatientStatus
from datetime import datetime

# Blueprint
patient_bp = Blueprint("patients", __name__, url_prefix="/api")
api = Api(patient_bp, doc="/docs")  # Swagger docs at /api/docs

# Patient model for Swagger
patient_model = api.model(
    "Patient",
    {
        "name": fields.String(required=True, description="Patient name"),
        "age": fields.Integer(required=True, description="Patient age"),
        "notes": fields.String(description="Additional notes"),
        "check_datetime": fields.String(description="Check date-time in ISO format"),
        "status": fields.String(
            enum=[status.name for status in PatientStatus],
            description="Status of the patient"
        ),
    }
)

# List + Create
@api.route("/patients")
class PatientList(Resource):
    @api.marshal_list_with(patient_model)
    def get(self):
        patients = Patient.query.all()
        return patients

    @api.expect(patient_model)
    @api.marshal_with(patient_model)
    def post(self):
        data = api.payload
        if "check_datetime" in data:
            data["check_datetime"] = datetime.fromisoformat(data["check_datetime"])
        if "status" in data:
            data["status"] = PatientStatus[data["status"]]
        patient = Patient(**data)
        db.session.add(patient)
        db.session.commit()
        return patient

# Retrieve, Update, Delete
@api.route("/patients/<int:id>")
class PatientResource(Resource):
    @api.marshal_with(patient_model)
    def get(self, id):
        patient = Patient.query.get_or_404(id)
        return patient

    @api.expect(patient_model)
    @api.marshal_with(patient_model)
    def put(self, id):
        patient = Patient.query.get_or_404(id)
        data = api.payload
        if "check_datetime" in data:
            data["check_datetime"] = datetime.fromisoformat(data["check_datetime"])
        if "status" in data:
            data["status"] = PatientStatus[data["status"]]
        for key, value in data.items():
            setattr(patient, key, value)
        db.session.commit()
        return patient
    

    def delete(self, id):
        patient = Patient.query.get_or_404(id)
        db.session.delete(patient)
        db.session.commit()
        return {"message": "Deleted"}, 204

batch_update_model = api.model(
    "PatientBatchUpdate",
    {
        "id": fields.Integer(required=True, description="ID of the patient"),
        "name": fields.String(description="Patient name"),
        "age": fields.Integer(description="Patient age"),
        "notes": fields.String(description="Additional notes"),
        "check_datetime": fields.String(description="Check date-time in ISO format"),
        "status": fields.String(
            enum=[status.name for status in PatientStatus],
            description="Status of the patient"
        ),
    }
)

@api.route("/patients/batch_update")
class PatientBatchUpdate(Resource):
    @api.expect([batch_update_model], validate=True)
    def put(self):
        """
        Batch update multiple patients.
        Expects a list of patient objects with `id` and fields to update.
        """
        updates = api.payload  # This is a list of patient updates
        if not updates:
            return {"error": "Empty payload"}, 400

        updated_ids = []
        invalid_ids = []

        for item in updates:
            patient_id = item.get("id")
            if not patient_id:
                continue  # skip invalid entries

            patient = Patient.query.get(patient_id)
            if not patient:
                invalid_ids.append(patient_id)
                continue

            # Update fields if provided
            if "name" in item:
                patient.name = item["name"]
            if "age" in item:
                patient.age = item["age"]
            if "notes" in item:
                patient.notes = item["notes"]
            if "check_datetime" in item:
                patient.check_datetime = datetime.fromisoformat(item["check_datetime"])
            if "status" in item:
                patient.status = PatientStatus[item["status"]]

            updated_ids.append(patient_id)

        db.session.commit()

        return {
            "updated_ids": updated_ids,
            "invalid_ids": invalid_ids,
            "message": "Batch update completed"
        }, 200