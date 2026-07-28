from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from app.extensions import db
from app.models.comment import Comment
from app.models.post import Post
from app.models.user import User
from app.models.notification import Notification

comment_bp = Blueprint("comment", __name__)

# Create comment


@comment_bp.route("/posts/<int:post_id>/comments", methods=["POST"])
@jwt_required()
def create_comment(post_id):

    data = request.get_json()

    content = data.get("content")

    if not content:
        return jsonify({"message": "Comment can not be empty"}), 400

    user_id = get_jwt_identity()

    post = Post.query.get(post_id)
    if not post:
        return jsonify({"message": "Post not found!"}), 404

    comment = Comment(
        content=content,
        user_id=user_id,
        post_id=post_id
    )
# Save comment
    db.session.add(comment)
    db.session.commit()

# Notification if someone comments on another user's post)
    if post.user_id != user_id:
        notification = Notification(
            user_id=post.user_id,
            message=f"{comment.user.username} commented on your post."
        )

        db.session.add(notification)
        db.session.commit()

    return jsonify({"message": "Comment added successfully."}), 201


# Get comments
@comment_bp.route("/posts/<int:post_id>/comments", methods=["GET"])
def get_comments(post_id):

    post = Post.query.get(post_id)
    if not post:
        return jsonify({"message": "Post not found!"}), 404

    comments = Comment.query.filter_by(post_id=post_id).all()

    comment_list = []

    for comment in comments:
        comment_list.append({
            "id": comment.id,
            "content": comment.content,
            "author": comment.user.username,
            "created_at": comment.created_at
        })

        return jsonify(comment_list), 200

# Update a comment


@comment_bp.route("/comments/<int:id>", methods=["PUT"])
@jwt_required()
def update_comment(id):

    user_id = get_jwt_identity()

    comment = Comment.query.get(id)
    if not comment:
        return jsonify({"message": "Comment not found!"}), 404

    if comment.user_id != user_id:
        return jsonify({"message": "Unauthorized."}), 403

    data = request.get_json()

    content = data.get("content")
    if content:
        comment.content = content

    db.session.commit()

    return jsonify({"message": "Comment updated successfully!"}), 200

# Delete comment


@comment_bp.route("/comments/<int:id>", methods=["DELETE"])
@jwt_required()
def delete_comment(id):

    user_id = get_jwt_identity()

    comment = Comment.query.get(id)
    if not comment:
        return jsonify({"message": "Comment not found!"}), 404
    if comment.user_id != user_id:
        return jsonify({"message": "Unauthorized."}), 403

    db.session.delete(comment)
    db.session.commit()

    return jsonify({"message": "Comment deleted successfully"}), 200
