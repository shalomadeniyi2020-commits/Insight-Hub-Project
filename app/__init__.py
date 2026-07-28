from flask import Flask
from app.routes import register_routes

from app.extensions import db, migrate, jwt, mail


def create_app():

    app = Flask(__name__)

    app.config.from_object('app.config.Config')

    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    mail.init_app(app)

    return app
