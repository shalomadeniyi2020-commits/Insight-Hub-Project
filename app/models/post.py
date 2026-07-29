# post.py
from datetime import datetime
from app.extensions import db

from app.extensions import db

post_tags = db.Table(
    "post_tags",
    db.Column(
        "post_id",
        db.Integer,
        db.ForeignKey("posts.id"),
        primary_key=True
    ),

    db.Column(
        "tag_id",
        db.Integer,
        db.ForeignKey("tags.id"),
        primary_key=True
    )
)


class Post(db.Model):
    __tablename__ = "posts"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    status = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(
        db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

# Foreign Key
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)

# Relationships
    comments = db.relationship('Comment', back_populates='post',
                               lazy=True, cascade="all, delete-orphan")
    likes = db.relationship('Like', backref='post',
                            lazy=True, cascade='all, delete-orphan')
    tags = db.relationship('Tag', secondary='post_tags',
                           back_populates='posts')

    def __repr__(self):
        return f"<Post {self.title}>"
