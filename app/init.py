from flask import Flask, Blueprint, jsonify, render_template
from sqlalchemy import text

from config import Config
from app.models import db


main_bp = Blueprint("main", __name__)


@main_bp.get("/health")
def healthcheck():
    return jsonify(status="ok")


@main_bp.get("/")
def index():
    return render_template("index.html")


def create_app(config_class: type[Config] = Config) -> Flask:
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)

    with app.app_context():
        db.session.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))
        db.session.commit()

    app.register_blueprint(main_bp)
    return app
