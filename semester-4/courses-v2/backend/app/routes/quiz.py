from flask import Blueprint, jsonify, request
from ..services.quiz_service import (
    add_answere,
    add_question,
    add_quiz,
    change_desc,
    change_exp,
    change_title,
    get_all_quizes,
    get_quiz_details_by_id,
    get_quizes_by_user_id,
    remove_answere,
    remove_question,
    remove_quiz,
    submit_quiz_result,
    switch_correct,
    update_answere,
    update_question,
    update_question_type,
    get_quiz_question_details_by_id
)

quiz_bp = Blueprint('quiz_bp', __name__)

@quiz_bp.route('/quiz', methods=['GET'])
def list_quizes():
    lessons = get_all_quizes()
    return jsonify(lessons), 200

@quiz_bp.route('/quiz', methods=['POST'])
def new_quiz():
    data = request.get_json()
    new_lesson = add_quiz(data)
    return jsonify(new_lesson), 201

@quiz_bp.route('/quiz/<quiz_id>', methods=["DELETE"])
def del_quiz(quiz_id):
    return remove_quiz(quiz_id), 202

@quiz_bp.route('/quiz/question', methods=['POST'])
def add_quest():
    data = request.get_json()
    new_lesson = add_question(data)
    return jsonify(new_lesson), 201

@quiz_bp.route('/quiz/question', methods=['PATCH'])
def change_question():
    data = request.get_json()
    new_lesson = update_question(data)
    return jsonify(new_lesson), 201

@quiz_bp.route('/quiz/question/type', methods=['PATCH'])
def change_question_type():
    data = request.get_json()
    new_lesson = update_question_type(data)
    return jsonify(new_lesson), 201


@quiz_bp.route('/quiz/question/<question_id>', methods=["DELETE"])
def del_quest(question_id):
    return remove_question(question_id), 202


@quiz_bp.route('/quiz/answere', methods=['POST'])
def add_ans():
    data = request.get_json()
    new_lesson = add_answere(data)
    return jsonify(new_lesson), 201

@quiz_bp.route('/quiz/answere/correct', methods=['PATCH'])
def toggle_correct():
    data = request.get_json()
    new_lesson = switch_correct(data)
    return jsonify(new_lesson), 201

@quiz_bp.route('/quiz/answere', methods=['PATCH'])
def change_answere():
    data = request.get_json()
    new_lesson = update_answere(data)
    return jsonify(new_lesson), 201


@quiz_bp.route('/quiz/answere/<answere_id>', methods=["DELETE"])
def del_ans(answere_id):
    return remove_answere(answere_id), 202


@quiz_bp.route('/quiz/rename', methods=['PATCH'])
def rename():
    data = request.get_json()
    return change_title(data), 201

@quiz_bp.route('/quiz/desc', methods=['PATCH'])
def title():
    data = request.get_json()
    return change_desc(data), 201

@quiz_bp.route('/quiz/exp', methods=['PATCH'])
def desc():
    data = request.get_json()
    return change_exp(data), 201


@quiz_bp.route('/quiz/user/<user_id>', methods=['GET'])
def get_user_quizes_endpoint(user_id):
    quizes = get_quizes_by_user_id(user_id)
    return jsonify(quizes), 200


@quiz_bp.route('/quiz/<quiz_id>', methods=['GET'])
def get_quiz_details_endpoint(quiz_id):
    quiz = get_quiz_details_by_id(quiz_id)
    if not quiz:
        return jsonify({"error": "Quiz not found"}), 404
    return jsonify(quiz), 200


@quiz_bp.route('/quiz/question/<question_id>', methods=['GET'])
def get_quiz_question_details_endpoint(question_id):
    quiz_question = get_quiz_question_details_by_id(question_id)
    if not quiz_question:
        return jsonify({"error": "Quiz question not found"}), 404
    return jsonify(quiz_question), 200


@quiz_bp.route('/quiz/submit', methods=['POST'])
def submit_quiz_result_endpoint():
    data = request.get_json() or {}
    required_fields = [
        'answers_correct',
        'answers_incorrect',
        'quiz_id',
        'student_lesson_id'
    ]

    missing = [field for field in required_fields if field not in data]
    if missing:
        return jsonify({"error": f"Missing fields: {', '.join(missing)}"}), 400

    result = submit_quiz_result(data)
    return jsonify(result), 201