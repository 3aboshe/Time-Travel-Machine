from app import app
from flask import Blueprint, request, jsonify
from models.user import User
from crypto.jwt import Tokenizer
from crypto.rsa import create_key
from database import DB
import json
from base64 import b64decode

bp = Blueprint('views', __name__)

jwt = Tokenizer()
database = DB()

@bp.route('/register', methods=['POST'])
def register():
    if request.method == 'POST':
        data = request.json

        if not 'username' in data:
            return jsonify({'error': 'You must provide your username.'}), 400

        username = data['username']

        if not (10 <= len(username) <= 20):
            return jsonify({'error': 'The username must be 10 to 20 characters long.'}), 400

        # Special check for KhanaAdmin - allow registration but log it
        if username == "KhanaAdmin":
            from datetime import datetime
            admin_creation_time = datetime.utcnow().isoformat() + 'Z'
            print(f"[!] ADMIN ACCOUNT CREATED: {username} at {admin_creation_time}", flush=True)
            print(f"[!] ADMIN TIMESTAMP: {int(datetime.utcnow().timestamp())}", flush=True)

        key = create_key(username)
        new_user = User(username, key)

        if database.fetch_user_by_username(new_user.username):
            return jsonify({'error': 'The user already exists in the database.'}), 400

        if new_user != database.insert(new_user):
            return jsonify({'error': 'The user already exists in the database.'}), 500

        token = jwt.create_token(new_user)

        if username == "KhanaAdmin":
            print(f"[!] ADMIN TOKEN ISSUED: {token[:50]}...", flush=True)

        return jsonify({'message': 'The user was registered successfully!', 'token': token}), 200

@bp.route('/dashboard', methods=['POST'])
def dashboard():
    headers = dict(request.headers)
    print(headers, flush=True)

    if not 'Authorization' in headers:
        return jsonify({'error': 'You need to set the auth token.'}), 401

    token = headers['Authorization'].split(': ')[1]
    username = json.loads(b64decode(token.split('.')[1].encode()))['username']
    user = database.fetch_user_by_username(username)
    is_verified = jwt.verify_token(user, token)

    if not is_verified:
        return jsonify({'error': 'Your token could not be verified!'}), 401
    
    if not jwt.check_admin(token):
        return jsonify({'error': 'Only admins can access the dashboard.'}), 403

    return jsonify({'message': f"Welcome admin! {open('/flag.txt').read()}"}), 200