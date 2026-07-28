from app.routes.auth import auth_bp
from app.routes.post import post_bp
from app.routes.comment import comment_bp
from app.routes.like import like_bp
from app.routes.notification import notification_bp
from app.routes.tag import tag_bp
from app.routes.admin import admin_bp


def register_routes(app):

    app.register_blueprint(auth_bp)
    app.register_blueprint(post_bp)
    app.register_blueprint(comment_bp)
    app.register_blueprint(like_bp)
    app.register_blueprint(notification_bp)
    app.register_blueprint(tag_bp)
    app.register_blueprint(admin_bp)
