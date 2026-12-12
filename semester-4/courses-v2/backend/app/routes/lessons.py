from flask import Blueprint, jsonify, request
from ..services.lesson_service import *

lesson_bp = Blueprint('lesson_bp', __name__)

@lesson_bp.route('/lesson', methods=['GET'])
def list_lessons():
    lessons = get_all_lessons()
    return jsonify(lessons), 200

@lesson_bp.route('/lesson', methods=['POST'])
def add_courses():
    data = request.get_json()
    new_lesson = add_lesson(data)
    return jsonify(new_lesson), 201

@lesson_bp.route('/lesson/<lesson_id>', methods=["DELETE"])
def del_lesson(lesson_id):
    return remove_lesson(lesson_id), 202

@lesson_bp.route('/lesson/rename', methods=['PATCH'])
def rename():
    data = request.get_json()
    return rename_lesson(data), 201

@lesson_bp.route('/lesson/switch', methods=['PATCH'])
def switch():
    data = request.get_json()
    return switch_lessons(data), 201


@lesson_bp.route('/lesson/details/<int:lesson_id>', methods=['GET'])
def get_lesson_details_endpoint(lesson_id):
    try:
        data = get_lesson_details(lesson_id)
        return jsonify(data), 200
    except Exception as e:
        print("BŁĄD:", str(e))
        return jsonify({'error': str(e)}), 500


@lesson_bp.route('/lesson/course/<int:student_course_id>', methods=['GET'])
def get_lessons_in_course_endpoint(student_course_id):
    try:
        lessons = get_lessons_in_course(student_course_id)
        return jsonify(lessons), 200
    except Exception as e:
        print("BŁĄD:", str(e))
        return jsonify({'error': str(e)}), 500


@lesson_bp.route('/lesson/name/<int:lesson_id>', methods=['GET'])
def get_lesson_name_endpoint(lesson_id):
    try:
        lesson_name = get_lesson_name(lesson_id)
        return jsonify({'name': lesson_name}), 200
    except Exception as e:
        print("BŁĄD:", str(e))
        return jsonify({'error': str(e)}), 500


@lesson_bp.route('/lesson/toggle/<int:lesson_id>', methods=['PATCH'])
def toggle_lesson_endpoint(lesson_id):
    body: dict = request.get_json()
    isDone = body.get('isDone')
    student_courses_id = body.get('studentCourseId')

    if isDone is None:
        return jsonify({"error": "Brak pola isDone w body"}), 400

    try:
        toggle_lesson(lesson_id, student_courses_id, isDone)
        return jsonify({'message': 'Status lekcji zaktualizowany', 'isDone': isDone}), 200

    except Exception as e:
        print("BŁĄD:", str(e))
        return jsonify({'error': str(e)}), 500