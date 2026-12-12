from sqlalchemy import text
from app import db

from .achievements_service import update_progress


def add_comment(data):

    result = db.session.execute(
        text("""
            SELECT add_comment(
                :text,
                :account_id,
                :lesson_or_course_id,
                :is_lesson
            ) AS comment_id
        """),
        data,
    )

    db.session.commit()

    comment_id = result.scalar_one()
    try:
        for achievement_id in [15, 16, 17]:
            update_progress({
                "account_id": data["account_id"],
                "achievement_id": achievement_id,
                "delta": 1
            })

    except Exception as e:
        print("Achievement error:", e)

    return {"comment_id": comment_id}


def delete_comment(comment_id):
    db.session.execute(text(
        "DELETE FROM comment WHERE id = :comment_id"),
        {"comment_id": comment_id }
    )
    db.session.commit()
    return {"status": "ok"}


def get_comments_by_lesson_or_course_id(lesson_or_course_id, is_lesson):
    result = db.session.execute(
        text("SELECT show_comments(:lesson_or_course_id, :is_lesson) AS comments"),
        {"lesson_or_course_id": lesson_or_course_id, "is_lesson": is_lesson}
    )
    row = result.mappings().first()
    if not row:
        return []
    return row["comments"]