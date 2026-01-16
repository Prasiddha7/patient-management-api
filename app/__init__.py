from flask import Flask
from app.extensions import db, migrate

def create_app():
    app = Flask(__name__)
    app.config.from_object("app.config.Config")

    db.init_app(app)
    migrate.init_app(app, db)

    # Import and register blueprint
    from app.resources.patient_resource import patient_bp
    app.register_blueprint(patient_bp)

    return app
