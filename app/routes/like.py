from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from app.extensions import db
from app.models.like import Like
from app.models.post import Post
from app.models.notification import Notification
from app.models.user import User


like_bp = Blueprint("like", __name__)

# Like a post


@like_bp.route("/posts/<int:post_id>/like", methods=["POST"])
@jwt_required()
def like_post(post_id):

    user_id = get_jwt_identity()

    post = Post.query.get(post_id)

    if not post:
        return jsonify({"message": "Post not found"}), 404

    existing_like = Like.query.filter_by(
        user_id=user_id,
        post_id=post_id
    ).first()

    if existing_like:
        return jsonify({"message": "You already liked this post"}), 400

    like = Like(
        user_id=user_id,
        post_id=post_id
    )
    db.session.add(like)
    db.session.commit()

    if post.user_id != user_id:
        notification = Notification(
            user_id=post.user_id,
            message=f"{like.user.username} liked your post."
        )
    db.session.add(notification)
    db.session.commit()

    return jsonify({"message": "Post liked successfully."}), 201

# Unlike a post


@like_bp.route("/posts/<int:post_id>/like", methods=["DELETE"])
@jwt_required()
def unlike_post(post_id):

    user_id = get_jwt_identity()

    like = Like.query.filter_by(
        user_id=user_id,
        post_id=post_id
    ).first()

    if not like:
        return jsonify({"message": "Like not found."}), 404

    db.session.delete(like)
    db.session.commit()

    return jsonify({"messsage": "Post unliked successfully"}), 200

# Get number of likes


@like_bp.route("/posts/<int:post_id>/likes", methods=["GET"])
def get_likes(post_id):

    post = Post.query.get(post_id)
    if not post:
        return jsonify({"message": "post not found"}), 404

    likes = Like.query.filter_by(
        post_id=post_id
    ).count()

    return jsonify({
        "post_id": post_id,
        "likes": likes
    }), 200
