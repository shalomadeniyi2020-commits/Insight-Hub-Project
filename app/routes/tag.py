from flask import Blueprint, jsonify

from app.models.tag import Tag
from app.models.post import Post

tag_bp = Blueprint("tag", __name__)

# Get all tags


@tag_bp.route("/tags", methods=["GET"])
def get_tags():

    tags = Tag.query.all()

    tag_list = []

    for tag in tags:
        tag_list.append({
            "id": tag.id,
            "name": tag.name
        })

    return jsonify(tag_list), 200

# Get all posts under a tag


@tag_bp.route("/tags/<string:tag_name>/posts", methods=["GET"])
def get_posts_by_tag(tag_name):

    tag = Tag.query.filter_by(name=tag_name).first()

    if not tag:
        return jsonify({"message": "Tag not found"}), 404

    posts = []

    for post in tag.posts:
        posts.append({
            "id": post.id,
            "title": post.title,
            "content": post.content,
            "author": post.user.username,
            "created_at": post.created_at
        })

    return jsonify(posts), 200
