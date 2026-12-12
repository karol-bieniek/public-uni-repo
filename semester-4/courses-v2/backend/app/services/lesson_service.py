from sqlalchemy import text
from app import db

def get_all_lessons():
    result = db.session.execute(text("SELECT * FROM lessons;"))
    return [dict(row) for row in result.mappings().all()]

def add_lesson(data):
    result = db.session.execute(text(
        "SELECT * FROM add_lesson(:name, :course_id)"),
        data
    )
    db.session.commit()
    return {"lesson_id": result.scalar()}


def remove_lesson(lesson_id):
    db.session.execute(text(
        "DELETE FROM lessons WHERE id = :lesson_id"),
        {"lesson_id": lesson_id}
    )
    db.session.commit()
    return {"status": "ok"}

def rename_lesson(data):
    db.session.execute(text(
        "UPDATE lessons SET name = :name WHERE id = :lesson_id;"),
        data
    )
    db.session.commit()
    return {"status": "ok"}


def switch_lessons(data):
    db.session.execute(text(
        "SELECT * FROM switch_lessons(:lesson_id_1, :lesson_id_2)"),
        data
    )
    db.session.commit()
    return {"status": "ok"}


def get_lesson_details(lesson_id):
    sql = text("SELECT get_lesson_details(:lesson_id)")
    result = db.session.execute(sql, {'lesson_id': lesson_id})
    row = result.scalar()
    return row


def get_lessons_in_course(student_course_id):
    sql = text(
            "SELECT les.id, les.name, les.order_number, les.course_id, sl.is_done, sl.id AS student_lesson_id "
            "FROM lessons les JOIN student_lesson sl ON les.id = sl.lesson_id "
            "WHERE sl.student_courses_id = :student_course_id "
            "ORDER BY les.order_number ASC"
        )
    result = db.session.execute(sql, {'student_course_id': student_course_id})
    return [dict(row) for row in result.mappings().all()]


def get_lesson_name(lesson_id):
    sql = text("SELECT name FROM lessons WHERE id = :lesson_id")
    result = db.session.execute(sql, {'lesson_id': lesson_id})
    row = result.scalar()
    return row



def toggle_lesson(lesson_id, student_courses_id, is_done):
    sql = text("UPDATE student_lesson SET is_done = :is_done WHERE lesson_id = :lesson_id AND student_courses_id = :student_courses_id")
    db.session.execute(sql, {
        'is_done': is_done,
        'lesson_id': lesson_id,
        'student_courses_id': student_courses_id
    })
    db.session.commit()