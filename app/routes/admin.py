from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from app.extensions import db
from app.models.user import User
from app.models.post import Post

admin_bp = Blueprint("admin", __name__)

# Get dashboard statistics


@admin_bp.route("/admin/dashboard", methods=["GET"])
@jwt_required()
def dashboard():

    user_id = get_jwt_identity()

    admin = User.query.get(user_id)

    if not admin or not admin.is_admin:
        return jsonify({"message": "Unauthorized"}), 403

    total_users = User.query.count()
    total_posts = Post.query.count()

    return jsonify({
        "total_users": total_users,
        "total_posts": total_posts
    }), 200

# View all users


@admin_bp.route("/admin/users", methods=["GET"])
@jwt_required()
def get_users():

    user_id = get_jwt_identity()

    admin = User.query.get(user_id)

    if not admin or not admin.is_admin:
        return jsonify({"message": "Unauthorized"}), 403

    users = User.query.all()

    user_list = []

    for user in users:
        user_list.append({
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "is_verified": user.is_verified,
            "is_blocked": user.is_blocked,
        })

    return jsonify(user_list), 200

# View all posts


@admin_bp.route("/admin/posts", methods=["GET"])
@jwt_required()
def get_posts():

    user_id = get_jwt_identity()

    admin = User.query.get(user_id)

    if not admin or not admin.is_admin:
        return jsonify({"message": "Unauthorized."}), 403

    posts = Post.query.all()

    post_list = []

    for post in posts:
        post_list.append({
            "id": post.id,
            "title": post.title,
            "author": post.user.username,
            "status": post.status
        })

    return jsonify(post_list), 200

# Block a user


@admin_bp.route("/admin/users/<int:id>/block", methods=["PUT"])
@jwt_required()
def block_user(id):

    user_id = get_jwt_identity()

    admin = User.query.get(user_id)

    if not admin or not admin.is_admin:
        return jsonify({"message": "Unauthorized."}), 403

    user = User.query.get(id)

    if not user:
        return jsonify({"message": "User not found"}), 404

    user.is_blocked = True

    db.session.commit()

    return jsonify({"message": "User blocked successfully"}), 200

# Unblock user


@admin_bp.route("/admin/users/<int:id>/unblock", methods=["PUT"])
@jwt_required()
def unblock_user(id):

    user_id = get_jwt_identity()

    admin = User.query.get(user_id)

    if not admin or not admin.is_admin:
        return jsonify({"message": "Unauthorized."}), 403

    user = User.query.get(id)

    if not user:
        return jsonify({"message": "User not found"}), 404

    user.is_blocked = False

    db.session.commit()

    return jsonify({"message": "User unblocked successfully"}), 200

# Delete a post


@admin_bp.route("/admin/posts/<int:id>", methods=["DELETE"])
@jwt_required()
def delete_post(id):

    user_id = get_jwt_identity()

    admin = User.query.get(user_id)

    if not admin or not admin.is_admin:
        return jsonify({"message": "Unauthorized"}), 403

    post = Post.query.get(id)

    if not post:
        return jsonify({"message": "Post not found"}), 404

    db.session.delete(post)
    db.session.commit()

    return jsonify({"message": "post deleted successfully"}), 200
