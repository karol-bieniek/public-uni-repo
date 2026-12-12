from flask import Blueprint, jsonify, request
from ..services.comment_service import *
comments_bp = Blueprint('comments_bp', __name__)

@comments_bp.route('/comments', methods=['POST'])
def add_comments():
    data = request.get_json()
    new_comment = add_comment(data)
    return jsonify(new_comment), 201

@comments_bp.route('/comments/<comment_id>', methods=['DELETE'])
def delete_comments(comment_id):
    result = delete_comment(comment_id)
    return jsonify(result), 200

@comments_bp.route('/comments/<lesson_or_course_id>', methods=['GET'])
def get_comments(lesson_or_course_id):
    is_lesson = request.args.get('is_lesson', 'true').lower() == 'true'
    comments = get_comments_by_lesson_or_course_id(lesson_or_course_id, is_lesson)
    return jsonify(comments), 200
