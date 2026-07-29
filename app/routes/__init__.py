from app.routes.auth import auth_bp
from app.routes.post import post_bp
from app.routes.comment import comment_bp
from app.routes.like import like_bp
from app.routes.notification import notification_bp
from app.routes.admin import admin_bp
from app.routes.tag import tag_bp


def register_routes(app):
    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(post_bp, url_prefix="/posts")
    app.register_blueprint(comment_bp, url_prefix="/comments")
    app.register_blueprint(like_bp, url_prefix="/likes")
    app.register_blueprint(notification_bp, url_prefix="/notifications")
    app.register_blueprint(admin_bp, url_prefix="/admin")
    app.register_blueprint(tag_bp, url_prefix="/tags")
