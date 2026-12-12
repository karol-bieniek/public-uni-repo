from flask import Blueprint, jsonify, request
from ..services.statistics_service import *
import logging

logger = logging.getLogger(__name__)
statistics_bp = Blueprint('statistics_bp', __name__)


@statistics_bp.route('/statistics/lessons/<int:userId>', methods=['GET'])
def get_completed_lessons_endpoint(userId):
    try:
        completed_lessons = get_completed_lessons(userId)
        return jsonify({'completed_lessons': completed_lessons}), 200
    except Exception as e:
        logger.error(f"Error in get_completed_lessons_endpoint for userId={userId}: {str(e)}")
        return jsonify({'error': str(e)}), 500

@statistics_bp.route('/statistics/quizzes/<int:userId>/<int:quizId>', methods=['GET'])
def get_quiz_completion_status_endpoint(userId, quizId):
    try:
        result = get_quiz_completion_status(userId, quizId) # gives a json
        return jsonify({'result': result}), 200
    except Exception as e:
        logger.error(f"Error in get_quiz_completion_status_endpoint for userId={userId}, quizId={quizId}: {str(e)}")
        return jsonify({'error': str(e)}), 500
    

@statistics_bp.route('/statistics/courses/<int:userId>/<int:courseId>', methods=['GET'])
def get_course_completion_status_endpoint(userId, courseId):
    try:
        result = get_course_completion_status(userId, courseId) # gives a json
        return jsonify({'result': result}), 200
    except Exception as e:
        logger.error(f"Error in get_course_completion_status_endpoint for userId={userId}, courseId={courseId}: {str(e)}")
        return jsonify({'error': str(e)}), 500