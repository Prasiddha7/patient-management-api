from datetime import datetime
from enum import Enum
from app.extensions import db

class PatientStatus(Enum):
    PENDING = "Pending"
    CHECKED = "Checked"
    FAILED = "Failed"

class Patient(db.Model):
    __tablename__ = "patients"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    notes = db.Column(db.Text)
    check_datetime = db.Column(db.DateTime, nullable=False)
    status = db.Column(db.Enum(PatientStatus), default=PatientStatus.PENDING, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<Patient {self.name} - {self.status.value}>"
