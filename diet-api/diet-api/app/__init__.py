from flask import Flask
from .database import db
from .routes import meals_bp


def create_app():
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///diet.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    app.register_blueprint(meals_bp)

    with app.app_context():
        db.create_all()

    return app
