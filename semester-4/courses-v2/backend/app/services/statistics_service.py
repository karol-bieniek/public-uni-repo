from sqlalchemy import text
from app import db


def get_completed_lessons(user_id):
    sql = text("SELECT get_users_completed_lessons(:user_id) AS completed_lessons;")
    result = db.session.execute(sql, {"user_id": user_id}).fetchone()
    
    if result is None:
        return 0
    
    completed_lessons = result.completed_lessons
    return completed_lessons if completed_lessons is not None else 0  # Returns integer


def get_quiz_completion_status(user_id, quiz_id):
    sql = text("SELECT get_quiz_completion_information(:user_id, :quiz_id) AS completed;")
    result = db.session.execute(sql, {"user_id": user_id, "quiz_id": quiz_id}).fetchone()
    return  result.completed if result is not None else None  # Returns a dictionary with keys 'answers_correct' and 'answers_incorrect'


def get_course_completion_status(user_id, course_id):
    sql = text("SELECT get_course_completion_information(:user_id, :course_id) AS completed;")
    result = db.session.execute(sql, {"user_id": user_id, "course_id": course_id}).fetchone()
    return result.completed if result is not None else None  # Returns a dictionary with keys 'completed_lessons' and 'total_lessons'