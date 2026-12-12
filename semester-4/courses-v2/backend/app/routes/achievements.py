from flask import Blueprint, jsonify, request
from ..services.achievements_service import *

achievements_bp = Blueprint('achievements_bp', __name__)


@achievements_bp.route('/', methods=['GET'])
def list_achievements():
    return jsonify(get_all_achievements()), 200


@achievements_bp.route('/<int:user_id>', methods=['GET'])
def user_achievements(user_id):
    return jsonify(get_user_achievements(user_id)), 200


@achievements_bp.route('/init/<int:user_id>', methods=['POST'])
def init_user(user_id):
    return jsonify(init_user_achievements(user_id)), 201


@achievements_bp.route('/progress', methods=['POST'])
def add_progress():
    data = request.get_json()
    return jsonify(update_progress(data)), 200