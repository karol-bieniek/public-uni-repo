from flask import Blueprint, jsonify, request
from ..services.subject_service import get_all_subjects, add_subject

subject_bp = Blueprint('subject_bp', __name__)

@subject_bp.route('/subjects', methods=['GET'])
def list_subjects():
    courses = get_all_subjects()
    return jsonify(courses), 200

@subject_bp.route('/subjects', methods=['POST'])
def add_sub():
    data = request.get_json()
    new_subejct = add_subject(data)
    return jsonify(new_subejct), 201
