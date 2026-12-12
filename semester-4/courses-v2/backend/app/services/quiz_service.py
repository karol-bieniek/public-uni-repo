from sqlalchemy import text
from app import db

from .achievements_service import update_progress


def get_all_quizes():
    result = db.session.execute(text("SELECT * FROM quiz;"))
    return [dict(row) for row in result.mappings().all()]

def add_quiz(data):
    sql = text("""
        INSERT INTO quiz (title, description, exp)
        VALUES ('Title', 'Description', 0)
        RETURNING id;
    """)

    result = db.session.execute(sql, data)
    row = result.scalar()
    db.session.commit()
    return {"quiz_id": row}


def change_title(data):
    db.session.execute(text(
        "UPDATE quiz SET title = :title WHERE id = :quiz_id;"),
        data
    )
    db.session.commit()
    return {"status": "ok"}

def change_desc(data):
    db.session.execute(text(
        "UPDATE quiz SET description = :desc WHERE id = :quiz_id;"),
        data
    )
    db.session.commit()
    return {"status": "ok"}

def change_exp(data):
    db.session.execute(text(
        "UPDATE quiz SET exp = :exp WHERE id = :quiz_id;"),
        data
    )
    db.session.commit()
    return {"status": "ok"}


def add_question(data):
    sql = text("""
        INSERT INTO quiz_question (type, question, quiz_id)
        VALUES (:type, :question, :quiz_id)
        RETURNING id;
    """)

    result = db.session.execute(sql, data)
    row = result.scalar()
    db.session.commit()
    return {"quiz_id": row}

def add_answere(data):
    result = db.session.execute(text(
        "SELECT add_answer(:answere, :question_id, :is_true);"),
        data
    )
    db.session.commit()
    return {"answere_id": result.scalar()}


def remove_quiz(quiz_id):
    db.session.execute(text(
        "DELETE FROM quiz WHERE id = :quiz_id"),
        {"quiz_id": quiz_id}
    )
    db.session.commit()
    return {"status": "ok"}

def remove_question(question_id):
    db.session.execute(text(
        "DELETE FROM quiz_question WHERE id = :question_id"),
        {"question_id": question_id}
    )
    db.session.commit()
    return {"status": "ok"}


def remove_answere(answere_id):
    db.session.execute(text(
        "DELETE FROM quiz_answer WHERE id = :answere_id"),
        {"answere_id": answere_id}
    )
    db.session.commit()
    return {"status": "ok"}

def switch_correct(data):
    sql = text("""
        SELECT switch_correct(:answere_id);
    """)
    
    db.session.execute(sql, data)
    db.session.commit()
    return {"status": "ok"}


def update_answere(data):
    db.session.execute(text(
        "UPDATE quiz_answer SET answer = :answere WHERE id = :answere_id;"),
        data
    )
    db.session.commit()
    return {"status": "ok"}


def update_question(data):
    db.session.execute(text(
        "UPDATE quiz_question SET question = :question WHERE id = :question_id;"),
        data
    )
    db.session.commit()
    return {"status": "ok"}

def update_question_type(data):
    result = db.session.execute(
        text("SELECT id, answer, is_correct FROM change_quiz_type(:question_id, :type);"),
        data
    )
    db.session.commit()
    
    return {
        "status": "ok",
        "answers": [
            {"id": r["id"], "answer": r["answer"], "is_correct": r["is_correct"]} 
            for r in result.mappings()
        ]
    }


def get_quizes_by_user_id(user_id):
    result = db.session.execute(
        text("SELECT get_users_quizes(:user_id) AS quizzes;"),
        {"user_id": user_id}
    )
    quizzes = result.scalar()
    return quizzes or []


def get_quiz_details_by_id(quiz_id):
    result = db.session.execute(
        text("SELECT get_quiz_details(:quiz_id) AS quiz;"),
        {"quiz_id": quiz_id}
    )
    quiz = result.scalar()
    return quiz


def get_quiz_question_details_by_id(question_id):
    result = db.session.execute(
        text("SELECT get_quiz_question_details(:question_id) AS question;"),
        {"question_id": question_id}
    )
    quiz_question = result.scalar()
    return quiz_question


def submit_quiz_result(data):
    try:
        sql = text("""
            INSERT INTO student_quiz (answers_correct, answers_incorrect, quiz_id, student_lesson_id)
            VALUES (:answers_correct, :answers_incorrect, :quiz_id, :student_lesson_id)
            ON CONFLICT (student_lesson_id, quiz_id)
            DO UPDATE SET
                answers_correct = EXCLUDED.answers_correct,
                answers_incorrect = EXCLUDED.answers_incorrect
            RETURNING id;
        """)

        result = db.session.execute(sql, data)
        quiz_result_id = result.fetchone()[0]
        db.session.commit()

        answers_incorrect = data.get("answers_incorrect", 0)
        account_id = data.get("account_id")
        for achievement_id in [5, 6, 7]:
            update_progress({
                "account_id": account_id,
                "achievement_id": achievement_id,
                "delta": 1
            })
        if answers_incorrect == 0:
            for achievement_id in [8, 9, 10]:
                update_progress({
                    "account_id": account_id,
                    "achievement_id": achievement_id,
                    "delta": 1
                })

        return quiz_result_id

    except Exception as e:
        db.session.rollback()
        print("Error in submit_quiz_result:", e)
        return None