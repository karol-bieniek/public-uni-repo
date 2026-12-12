from sqlalchemy import text
from app import db

from .achievements_service import update_progress


def get_all_courses():
    query = text("""
        SELECT
            c.id,
            c.name,
            c.description,
            c.difficulty,
            c.editor_id,
            COALESCE(ARRAY_AGG(DISTINCT s.subject) FILTER (WHERE s.subject IS NOT NULL), '{}') AS subjects,
            COUNT(DISTINCT sc_student.student_id) AS popularity,
            ROUND(AVG(sc_student.rating), 2) AS avg_rating
        FROM courses c
        -- Joins for subjects
        LEFT JOIN subject_courses sc ON c.id = sc.course_id
        LEFT JOIN subjects s ON sc.subject_id = s.id
        -- Join for student registrations and ratings
        LEFT JOIN student_courses sc_student ON c.id = sc_student.course_id
        GROUP BY c.id
        ORDER BY c.id DESC;
    """)

    result = db.session.execute(query)
    return [dict(row) for row in result.mappings().all()]

def add_course(data):
    result = db.session.execute(text(
        "SELECT * FROM add_course(:name, :description, :difficulty, :editor_id)"),
        data
    )
    db.session.commit()
    return {"course_id": result.scalar()}

def add_subjects(course_id, subjects):
    db.session.execute(text("DELETE FROM subject_courses WHERE course_id = :course_id;"), {"course_id": course_id})

    for name in subjects:
        query = text("""
            SELECT add_subject(:course_id, :subject);
        """)
        db.session.execute(query, {"course_id": course_id, "subject": name})
    db.session.commit()

def get_courses_by_editor_id(editor_id):
    querry = text("""
        SELECT * FROM get_courses_by_editor(:editor_id);
    """)
    result = db.session.execute(querry, {"editor_id": editor_id})
    return [dict(row) for row in result.mappings().all()]


def get_course_by_id(course_id):
    query = text("SELECT get_course_details(:id) as course_data")
    result = db.session.execute(query, {"id": course_id}).mappings().first()
    return result['course_data'] if result else None


def remove_course(course_id):
    db.session.execute(text(
        "DELETE FROM courses WHERE id = :course_id"),
        {"course_id": course_id}
    )
    db.session.commit()
    return {"status": "ok"}

def rename_course(data):
    db.session.execute(text(
        "UPDATE courses SET name = :name WHERE id = :course_id;"),
        data
    )
    db.session.commit()
    return {"status": "ok"}

def change_description(data):
    db.session.execute(text(
        "UPDATE courses SET description = :description WHERE id = :course_id;"),
        data
    )
    db.session.commit()
    return {"status": "ok"}

def get_course_by_student_id(student_id):
    sql = text("""
                SELECT
                    courses.id,
                    courses.description,
                    courses.difficulty,
                    courses.name,
                    courses.editor_id,
                    student_courses.id AS student_course_id
                FROM courses
                JOIN student_courses ON courses.id = student_courses.course_id
                WHERE
                    student_courses.student_id = :student_id AND student_courses.is_active = TRUE;
        """)

    rows = db.session.execute(sql, {"student_id": student_id}).mappings()

    courses_list = [dict(row) for row in rows]

    return courses_list



def get_avaliable_courses(student_id):
    sql = text("""SELECT c.*
                FROM courses c
                WHERE c.id NOT IN (
                    SELECT course_id
                    FROM student_courses
                    WHERE student_id = :student_id AND is_active = TRUE
                )""")


    rows = db.session.execute(sql, {"student_id": student_id}).mappings()
    courses_list = [dict(row) for row in rows]

    return courses_list


def unenroll_student_from_course(course_id, student_id):

    sql = text("""UPDATE student_courses
                  SET is_active = FALSE
                  WHERE student_id = :student_id AND course_id = :course_id;""")
    db.session.execute(sql, {"student_id": student_id, "course_id": course_id})
    db.session.commit()


def enroll_student_to_course(course_id, student_id):

    sql = text("""CALL enroll_to_course(:course_id, :student_id)""")
    db.session.execute(sql, {
        "course_id": course_id,
        "student_id": student_id
    })

    db.session.commit()
    try:
        for achievement_id in [2, 11, 12, 13]:
            update_progress({
                "account_id": student_id,
                "achievement_id": achievement_id,
                "delta": 1
            })

    except Exception as e:
        print("Achievement error:", e)

    return {"status": "enrolled"}


def get_course_name(course_id):
    sql = text("SELECT name FROM courses WHERE id = :course_id")
    result = db.session.execute(sql, {'course_id': course_id})
    row = result.scalar()
    return row


def get_course_rating(course_id):
    sql = text("SELECT get_course_rating(:course_id) AS rating")
    result = db.session.execute(sql, {'course_id': course_id}).mappings().first()
    return result['rating'] if result else None


def is_user_enrolled_in_course(course_id, student_id):
    sql = text("""
        SELECT EXISTS (
            SELECT 1
            FROM student_courses
            WHERE course_id = :course_id AND student_id = :student_id AND is_active = TRUE
        ) AS is_enrolled
    """)
    result = db.session.execute(sql, {"course_id": course_id, "student_id": student_id}).mappings().first()
    return result['is_enrolled'] if result else False


def submit_course_rating(data):
    sql = text("""
        SELECT submit_course_rating(:student_id, :course_id, :rating)
    """)
    db.session.execute(sql, data)
    db.session.commit()


def get_users_course_rating(course_id, student_id):
    sql = text("""
        SELECT rating AS rating
        FROM student_courses
        WHERE course_id = :course_id AND student_id = :student_id AND is_active = TRUE
    """)
    result = db.session.execute(sql, {"course_id": course_id, "student_id": student_id}).mappings().first()
    return result['rating'] if result else None