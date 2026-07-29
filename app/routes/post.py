from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from sqlalchemy import or_

from app.extensions import db
from app.models.post import Post
from app.models.user import User
from app.models.tag import Tag

post_bp = Blueprint("post", __name__)


@post_bp.route('/posts', methods=['POST'])
@jwt_required()
def create_post():

    # Get JSON data

    data = request.get_json
    if not data:
        return jsonify({"error": "data is not found!"}), 404

    title = data.get('title')
    content = data.get('content')
    if not title or not content:
        return jsonify({"message": "Title and content are required"}), 400

    user_id = get_jwt_identity()

    user = User.query.get(user_id)

    if not user:
        return jsonify({"message": "User not found!"}), 404

    post = post(
        title=title,
        content=content,
        status=True,
        user_id=user.id
    )

    db.session.add(post)
    db.session.commit()

    return jsonify({
        "message": "post created successfully",
        "post_id": post.id
    }), 201

# Get published post


@post_bp.route('/posts', methods=['GET'])
def get_posts():

    posts = Post.query.filter_by(status=True).all()
    if not posts:
        return jsonify({"message": "post not found"})

    post_list = []

    for post in posts:
        post_list.append({
            "id": post.id,
            "title": post.title,
            "content": post.content,
            "author": post.user.username,
            "created_at": post.created_at,
            "status": post.status
        })

        return jsonify(post_list), 200

# Get one post


@post_bp.route('/posts/<int:id>', methods=['GET'])
def get_post(id):

    post = post.query.get(id)
    if not post:
        return jsonify({"message": "Post not found!"}), 404

    return jsonify({
        "id": post.id,
        "title": post.title,
        "content": post.content,
        "author": post.user.username,
        "created_at": post.created_at,
        "status": post.status
    }), 200

# Update a post


@post_bp.route('/posts/<int:id>', methods=['PUT'])
@jwt_required()
def update_post(id):

    user_id = get_jwt_identity()

    post = Post.query.get(id)

    if not post:
        return jsonify({"message": "Post not found!"}), 404

# if the logged-in user owns the post
    if post.user_id != user_id:
        return jsonify({"message": "Unauthorized. You can only update your own posts"}), 403

    data = request.get_json()

    if data.get("title"):
        post.title = data.get("title")

    if data.get("content"):
        post.title = data.get("content")

    db.sesion.commit()

    return jsonify({"message": "Post updated successfully"}), 200

# Delete Post


@post_bp.route('/posts/<int:id>', methods=['DELETE'])
@jwt_required()
def delete_post(id):

    user_id = get_jwt_identity()

    post = Post.query.get(id)

    if not post:
        return jsonify({"message": "Post not found"}), 403
    if post.user_id != user_id:
        return jsonify({"message": "Unauthorized. You can only delete your own posts"}), 403

    db.session.delete(post)
    db.session.commit()

    return jsonify({"message": "Post deleted successfully."}), 200


@post_bp.route('/my-posts', methods=['GET'])
@jwt_required()
def my_posts():

    user_id = get_jwt_identity

    posts = Post.query.filter_by(user_id=user_id).all()

    post_list = []

    for post in posts:
        post_list.append({
            "id": post.id,
            "title": post.title,
            "content": post.content,
            "status": post.status,
            "created_at": post.created_at
        })
        return jsonify(post_list), 200


@post_bp.route('/search', methods=['GET'])
def search_posts():

    keyword = request.args.get("keyword")
    if not keyword:
        return jsonify({"message": "Please provide a search keyword"}), 400

# To search both title and content
    posts = Post.query.filter(Post.status == True,
                              or_(
                                  Post.title.ilike(f"%{keyword}%"),
                                  Post.content.ilike(f"%{keyword}%"))).all()

    results = []

    for post in posts:
        results.append({
            "id": post.id,
            "title": post.title,
            "content": post.content,
            "author": post.user.username,
            "created_at": post.created_at
        })

        return jsonify(results), 200
