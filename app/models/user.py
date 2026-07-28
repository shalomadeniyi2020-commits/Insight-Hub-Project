# user model

from datetime import datetime
from app.extensions import db
from werkzeug.security import generate_password_hash, check_password_hash


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    bio = db.Column(db.Text, nullable=True)
    profile_picture = db.Column(db.String(200), nullable=True)
    is_verified = db.Column(db.Boolean, default=False)
    is_blocked = db.Column(db.Boolean, default=False)
    is_admin = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    comments = db.relationship(
        'Comment', backref='user', lazy=True, cascade='all, delete-orphan')
    posts = db.relationship('Post', backref='user',
                            lazy=True, cascade='all, delete-orphan')
    notifications = db.relationship(
        'Notification', backref='user', lazy=True, cascade='all, delete-orphan')
    likes = db.relationship('Like', backref='user',
                            lazy=True, cascade='all, delete-orphan')
    otps = db.relationship('OTP', backref='user',
                           lazy=True, cascade='all, delete-orphan')


def set_password(self, password):
    self.password_hash = generate_password_hash(password)


def check_password(self, password):
    return check_password_hash(self.password_hash, password)


def __repr__(self):
    return f"<User {self.username}>"
