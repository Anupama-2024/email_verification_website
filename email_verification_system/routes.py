from flask import Blueprint, request, jsonify, redirect, url_for
from models import db, User
from tasks import send_verification_email
import re

bp = Blueprint('main', __name__)

@bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')

    if not email or not password:
        return jsonify({'error': 'Email and password are required'}), 400

    # Basic email validation
    if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
        return jsonify({'error': 'Invalid email format'}), 400

    if User.query.filter_by(email=email).first():
        return jsonify({'error': 'Email already registered'}), 400

    user = User(email=email)
    user.set_password(password)
    user.generate_verification_token()
    db.session.add(user)
    db.session.commit()

    # Send verification email asynchronously
    send_verification_email.delay(email, user.verification_token)

    return jsonify({'message': 'Registration successful. Check your email for verification.'}), 201

@bp.route('/activate/<token>', methods=['GET'])
def activate(token):
    user = User.query.filter_by(verification_token=token).first()
    if not user:
        return jsonify({'error': 'Invalid or expired token'}), 400

    user.is_active = True
    user.verification_token = None  # Clear token after activation
    db.session.commit()

    return jsonify({'message': 'Account activated successfully!'}), 200
