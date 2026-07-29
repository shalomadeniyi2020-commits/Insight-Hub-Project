# authentication routes

from flask import Blueprint, request, jsonify
from datetime import datetime
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity

from app.extensions import db
from app.models.user import User
from app.models.otp import OTP
from app.utils.otp import generate_otp
from app.utils.email_service import send_otp_email


auth_bp = Blueprint('auth', __name__)

# register route


@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    username = data.get('username')
    email = data.get('email')
    password = data.get('password')

    if not username or not email or not password:
        return jsonify({'message': 'Missing required fields'}), 400

# check if user already exists
    if User.query.filter_by(username=username).first():
        return jsonify({'message': 'Username already exists'}), 400

    if User.query.filter_by(email=email).first():
        return jsonify({'message': 'Email already exists'}), 400

# hash the password
    user = User(username=username, email=email)
    user.set_password(password)
    db.session.add(user)
    db.session.commit()

    otp = OTP(
        otp_code=generate_otp(),
        user_id=user.id
    )

    db.session.add(otp)
    db.session.commit()

    print("OTP:", otp.otp_code)

    return jsonify({
        "message": "User registered successfully",
        "user_id": user.id
    }), 201

# verify OTP route


@auth_bp.route('/verify-otp', methods=['POST'])
def verify_otp():
    data = request.get_json()

    otp = data.get("otp")
    email = data.get("email")

    if not otp or not email:
        return jsonify({"message": "Missing required fields"}), 400

    user = User.query.filter_by(email=email).first()

    if not user:
        return jsonify({"message": "User not found"}), 404

    otp_record = OTP.query.filter_by(
        otp_code=str(otp),
        user_id=user.id,
        is_used=False
    ).first()

    print("Email received:", email)
    print("OTP received:", otp)
    print("OTP from DB:", otp_record.otp_code if otp_record else "None")

    if not otp_record:
        return jsonify({"message": "Invalid OTP"}), 400

    if otp_record.expires_at < datetime.utcnow():
        return jsonify({"message": "OTP expired"}), 400

    user.is_verified = True
    otp_record.is_used = True

    db.session.commit()

    return jsonify({"message": "OTP verified successfully"}), 200


# Login route
@auth_bp.route('/login', methods=['POST'])
def login():

    data = request.get_json()

    email = data.get('email')
    password = data.get('password')

    user = User.query.filter_by(email=email).first()

    if not user or not user.check_password(password):
        return jsonify({"message": "Invalid email or password"}), 401

    if not user.is_verified:
        return jsonify({"message": "Please verify your account"}), 403
    if user.is_blocked:
        return jsonify({"message": "Account has been blocked"}), 403

    access_token = create_access_token(identity=user.id)

    return jsonify({
        "message": "Login successful",
        "access_token": access_token
    }), 200

# Request a new OTP route


@auth_bp.route('/request-otp', methods=['POST'])
def request_otp():
    data = request.get_json()
    user_id = data.get('user_id')

    if not user_id:
        return jsonify({'message': 'Missing required fields'}), 400

    # Check if user exists
    user = User.query.get(user_id)

    if not user:
        return jsonify({'message': 'User not found'}), 404

    # Generate OTP
    otp = OTP(
        otp_code=generate_otp(),
        user_id=user.id
    )

    # Save OTP
    db.session.add(otp)
    db.session.commit()

    # Send OTP email
    send_otp_email(user.email, otp.otp_code)

    return jsonify({"message": "New OTP sent"}), 200

# Forgot password


@auth_bp.route('/forgot-password', methods=['POST'])
def forgot_password():
    data = request.get_json()
    email = data.get('email')

    if not email:
        return jsonify({'message': 'email is required'}), 400

# check if user already exists
    user = User.query.filter_by(email=email).first()

    if not user:
        return jsonify({'message': 'User not found'})

    otp = OTP(
        otp_code=generate_otp(),
        user_id=user.id
    )

    db.session.add(otp)
    db.session.commit()

    send_otp_email(user.email, otp.otp_code)

    return jsonify({"message": "OTP sent to email"}), 200

# reset_password route


@auth_bp.route('/reset-password', methods=['POST'])
def reset_password():
    data = request.get_json()

    email = data.get("email")
    otp_code = data.get("otp")
    new_password = data.get("new_password")

# Check required fields
    if not email or not otp_code or not new_password:
        return jsonify({'message': 'email, OTP and new password are required'}), 400

# Check if user exists
    user = User.query.filter_by(email=email).first()

    if not user:
        return jsonify({"message": "User not found."}), 404

# Find the OTP
    otp = OTP.query.filter_by(
        user_id=user.id,
        otp_code=otp_code,
        is_used=False
    ).first()

    if not otp:
        return jsonify({"message": "Invalid OTP."}), 400

# Check if OTP has expired
    if otp.expires_at < datetime.utcnow():
        return jsonify({"message": "OTP has expired."}), 400

# Update password
    user.set_password(new_password)

# Mark OTP as used
    otp.is_used = True
    db.session.commit()

    return jsonify({"message": "Password reset successful."}), 200

# Get Logged-in User Profile


@auth_bp.route("/profile", methods=["GET"])
def profile():
    pass


# Update Profile
@auth_bp.route("/profile", methods=["PUT"])
def update_profile():
    pass
