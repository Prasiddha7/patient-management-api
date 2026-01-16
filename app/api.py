from flask import Blueprint
from flask_restx import Api

from app.resources.patient_resource import patient_ns

api_bp = Blueprint("api", __name__, url_prefix="/")

api = Api(
    api_bp,
    title="Patient Management API",
    version="1.0",
    doc="/docs", 
    serve_challenge_on_403=False,
    validate=True,
    default_label="Patient APIs",
)

api.add_namespace(patient_ns, path="/patients")

