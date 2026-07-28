from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from app.extensions import db
from app.models.notification import Notification


notification_bp = Blueprint("notification", __name__)

# Get all notifications


@notification_bp.route("/notifications", methods=["GET"])
@jwt_required()
def get_notifications():

    user_id = get_jwt_identity()

    notifications = Notification.query.filter_by(
        user_id=user_id
    ).order_by(
        Notification.created_at.desc()
    ).all()

    notification_list = []

    for notification in notifications:
        notification_list.append({
            "id": notification.id,
            "message": notification.message,
            "is_read": notification.is_read,
            "created_at": notification.created_at
        })

    return jsonify(notification_list), 200

# Mark notification as read


@notification_bp.route("/notifications/<int:id>/read", methods=["PUT"])
@jwt_required()
def mark_as_read(id):

    user_id = get_jwt_identity()

    notification = Notification.query.get(id)

    if not notification:
        return jsonify({"message": "Notification not found."}), 404

    if notification.user_id != user_id:
        return jsonify({"message": "Unauthorized."}), 403

    notification.is_read = True

    db.session.commit()

    return jsonify({"message": "Notification marked as read"}), 200

# Delete notification


@notification_bp.route("/notifications/<int:id>", methods=["DELETE"])
@jwt_required()
def delete_notification(id):

    user_id = get_jwt_identity()

    notification = Notification.query.get(id)

    if not notification:
        return jsonify({"message": "Notification not found."}), 404

    if notification.user_id != user_id:
        return jsonify({"message": "Unauthorized."}), 403

    db.session.delete(notification)
    db.session.commit()

    return jsonify({"message": "Notification deleted successfully"})
