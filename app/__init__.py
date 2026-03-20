from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from app.config import get_config
from app.utils.logger import setup_logger
import logging

db = SQLAlchemy()


def create_app():
    app = Flask(__name__)
    cfg = get_config()
    app.config.from_object(cfg)

    setup_logger(cfg.LOG_LEVEL, cfg.LOG_FILE)
    logger = logging.getLogger(__name__)
    logger.info("Starting Healthcare App")

    db.init_app(app)

    from app.routes.patients import patients_bp
    from app.routes.appointments import appointments_bp
    from app.routes.notifications import notifications_bp
    from app.routes.health import health_bp

    app.register_blueprint(patients_bp, url_prefix="/api/v1")
    app.register_blueprint(appointments_bp, url_prefix="/api/v1")
    app.register_blueprint(notifications_bp, url_prefix="/api/v1")
    app.register_blueprint(health_bp)

    logger.info("Blueprints registered successfully")
    return app
