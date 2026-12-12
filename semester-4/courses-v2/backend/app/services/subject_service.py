from sqlalchemy import text
from psycopg2 import sql
from app import db

def get_all_subjects():
    result = db.session.execute(text("SELECT * FROM subjects;"))
    return [dict(row) for row in result.mappings().all()]

def add_subject(data):
    result = db.session.execute(text(
        "SELECT * FROM add_subject(:course_id, :subject)"),
        data
    )
    db.session.commit()
    return {"subject_id": result.scalar()}