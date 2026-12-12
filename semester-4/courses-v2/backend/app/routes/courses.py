from flask import Blueprint, jsonify, request
from ..services.course_service import *
courses_bp = Blueprint('courses_bp', __name__)

@courses_bp.route('/courses', methods=['GET'])
def list_courses():
    courses = get_all_courses()
    return jsonify(courses), 200

@courses_bp.route('/courses/editor/<editor_id>', methods=['GET'])
def list_editor_courses(editor_id):
    courses = get_courses_by_editor_id(editor_id)
    return jsonify(courses), 200

@courses_bp.route('/courses', methods=['POST'])
def add_courses():
    data = request.get_json()
    new_course = add_course(data)
    return jsonify(new_course), 201

def get_editors_courses():
    data = request.get_json()
    courses = get_courses_by_editor_id(data["editor_id"])
    return jsonify(courses), 200

@courses_bp.route('/courses/<course_id>', methods=['GET'])
def get_course(course_id):
    course = get_course_by_id(course_id)
    if course:
        return jsonify(course), 200
    return jsonify({"error": "Course not found"}), 404

@courses_bp.route('/courses/<course_id>/subjects', methods=['POST'])
def add_course_subject(course_id):
    data = request.get_json()
    subject_names = data.get('subjects', [])

    add_subjects(course_id, subject_names)
    return jsonify({"message": "linked"}), 201


@courses_bp.route('/courses/<course_id>', methods=["DELETE"])
def del_lesson(course_id):
    return remove_course(course_id), 202

@courses_bp.route('/courses/rename', methods=['PATCH'])
def rename():
    data = request.get_json()
    return rename_course(data), 201

@courses_bp.route('/courses/desc', methods=['PATCH'])
def change_desc():
    data = request.get_json()
    return change_description(data), 201


@courses_bp.route('/courses/student/<int:student_id>', methods=['GET'])
def get_course_by_student_endpoint(student_id):
    courses = get_course_by_student_id(student_id)
    return jsonify(courses), 200


@courses_bp.route('/courses/avaliable/<int:student_id>', methods=['GET'])
def get_avaliable_courses_endpoint(student_id):
    try:
        avaliable_courses = get_avaliable_courses(student_id)
        return jsonify(avaliable_courses), 200
    except Exception as e:
        print(e)
        return jsonify({"error": str(e)}), 500



@courses_bp.route('/courses/unenroll/<int:course_id>/<int:student_id>', methods=['PATCH'])
def unenroll_student_from_course_endpoint(course_id, student_id):
    try:
        unenroll_student_from_course(course_id, student_id)
        return jsonify({'success': True}), 200
    except Exception as e:
        print("BŁĄD:", str(e))
        return jsonify({'error': str(e)}), 500


@courses_bp.route('/courses/enroll/<int:course_id>/<int:student_id>', methods=['POST'])
def enroll_to_course_endpoint(course_id, student_id):
    try:
        enroll_student_to_course(course_id, student_id)
        return jsonify({'success': True}), 200
    except Exception as e:
        print("BŁĄD:", str(e))
        return jsonify({'error': str(e)}), 500
    

@courses_bp.route('/courses/name/<int:course_id>', methods=['GET'])
def get_course_name_endpoint(course_id):
    try:
        course_name = get_course_name(course_id)
        return jsonify({'name': course_name}), 200
    except Exception as e:
        print("BŁĄD:", str(e))
        return jsonify({'error': str(e)}), 500


@courses_bp.route('/courses/rating/<int:course_id>', methods=['GET'])
def get_course_rating_endpoint(course_id):
    try:
        rating = get_course_rating(course_id)
        return jsonify({'rating': rating}), 200
    except Exception as e:
        print("BŁĄD:", str(e))
        return jsonify({'error': str(e)}), 500

@courses_bp.route('/courses/rating/<int:course_id>/<int:student_id>', methods=['POST'])
def submit_course_rating_endpoint(course_id, student_id):
    data = request.get_json()
    data['course_id'] = course_id
    data['student_id'] = student_id
    try:
        submit_course_rating(data)
        return jsonify({'success': True}), 200
    except Exception as e:
        print("BŁĄD:", str(e))
        return jsonify({'error': str(e)}), 500


@courses_bp.route('/courses/is_enrolled/<int:course_id>/<int:student_id>', methods=['GET'])
def is_user_enrolled_in_course_endpoint(course_id, student_id):
    try:
        is_enrolled = is_user_enrolled_in_course(course_id, student_id)
        return jsonify({'is_enrolled': is_enrolled}), 200
    except Exception as e:
        print("BŁĄD:", str(e))
        return jsonify({'error': str(e)}), 500


@courses_bp.route('/courses/rating/<int:course_id>/<int:student_id>', methods=['GET'])
def get_users_course_rating_endpoint(course_id, student_id):
    try:
        rating = get_users_course_rating(course_id, student_id)
        return jsonify({'rating': rating}), 200
    except Exception as e:
        print("BŁĄD:", str(e))
        return jsonify({'error': str(e)}), 500