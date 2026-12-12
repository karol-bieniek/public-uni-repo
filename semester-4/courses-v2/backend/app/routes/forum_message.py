from flask import Blueprint, jsonify, request
from ..services.forum_message_service import (
    get_posts,
    create_post,
    create_reply,
    get_replies
)

forum_bp = Blueprint('forum_bp', __name__)


@forum_bp.route('/posts', methods=['GET'])
def list_posts():
    posts = get_posts()
    return jsonify(posts), 200


@forum_bp.route('/posts', methods=['POST'])
def add_post():
    data = request.get_json()
    new_post = create_post(data)
    return jsonify(new_post), 201


@forum_bp.route('/reply', methods=['POST'])
def reply():
    data = request.get_json()
    result = create_reply(data)
    return jsonify(result), 201


@forum_bp.route('/posts/<int:post_id>/replies', methods=['GET'])
def replies(post_id):
    result = get_replies(post_id)
    return jsonify(result), 200