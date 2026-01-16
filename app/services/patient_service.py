from datetime import datetime
from app.extensions import db
from app.models.patient import Patient, PatientStatus

class PatientService:

    @staticmethod
    def get_all():
        return Patient.query.all()

    @staticmethod
    def get_by_id(patient_id):
        return Patient.query.get(patient_id)

    @staticmethod
    def create(data: dict) -> Patient:
        if isinstance(data.get("check_datetime"), str):
            data["check_datetime"] = datetime.fromisoformat(
                data["check_datetime"]
            )

        if isinstance(data.get("status"), str):
             data["status"] = PatientStatus[data["status"].upper()]

        patient = Patient(**data)
        db.session.add(patient)
        db.session.commit()
        return patient


    @staticmethod
    def update(patient: Patient, data: dict) -> Patient:
        if "check_datetime" in data and isinstance(data["check_datetime"], str):
            data["check_datetime"] = datetime.fromisoformat(
                data["check_datetime"]
            )

        if "status" in data and isinstance(data["status"], str):
            data["status"] = PatientStatus(data["status"])

        for key, value in data.items():
            setattr(patient, key, value)

        db.session.commit()
        return patient


    @staticmethod
    def delete(patient):
        db.session.delete(patient)
        db.session.commit()
        return True