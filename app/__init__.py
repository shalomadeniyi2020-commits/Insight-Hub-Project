from flask import Flask
from app.config import Config
from app.extensions import db, migrate, jwt, mail
from app.routes import register_routes

# Import ALL models
from app.models import *


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    mail.init_app(app)

    register_routes(app)

    return app
