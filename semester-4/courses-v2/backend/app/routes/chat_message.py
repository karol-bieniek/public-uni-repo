from flask import Blueprint, request, jsonify
from ..services.chat_message_service import *

chat_bp = Blueprint('chat', __name__)

@chat_bp.route('/history', methods=['GET'])
def chat_history():
    logged_id = request.args.get('logged_id', type=int)
    chat_with_id = request.args.get('chat_with_id', type=int)

    if not logged_id or not chat_with_id:
        return jsonify({"error": "Brakujące parametry logged_id lub chat_with_id"}), 400

    try:
        history = get_chat_history(logged_id, chat_with_id)
        return jsonify(history), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@chat_bp.route('/send', methods=['POST'])
def send_message():
    data = request.get_json()

    if not data or 'sender_id' not in data or 'receiver_id' not in data or 'message' not in data:
        return jsonify({"error": "Niepełne dane wiadomości"}), 400

    if not data['message'].strip():
        return jsonify({"error": "Wiadomość nie może być pusta"}), 400

    try:
        res = send_chat_message(data)
        return jsonify(res), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@chat_bp.route('/active/<int:logged_id>', methods=['GET'])
def active_chats(logged_id):
    """Endpoint: GET /chat/active/1"""
    try:
        chats = get_active_chats(logged_id)
        return jsonify(chats), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@chat_bp.route('/users/<int:logged_id>', methods=['GET'])
def all_users(logged_id):
    """Endpoint: GET /chat/users/10"""
    try:
        users = get_all_users_except_me(logged_id)
        return jsonify(users), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500