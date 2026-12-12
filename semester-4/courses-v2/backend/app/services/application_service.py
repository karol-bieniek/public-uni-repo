from sqlalchemy import text
from app import db


def get_pending_applications():
    result = db.session.execute(text("""
        SELECT
            account.*,
            applications.*
        FROM applications
        JOIN account
            ON applications.account_id = account.id
        WHERE applications.status = 'PENDING';
    """))
    return [dict(row) for row in result.mappings().all()]



def add_application(data):
    account_id = data.get('account_id')
    target_role = data.get('type')

    check_sql = text("""
        SELECT id FROM applications
        WHERE account_id = :account_id AND status = 'PENDING'
        LIMIT 1;
    """)
    existing_app = db.session.execute(check_sql, {"account_id": account_id}).scalar()

    if existing_app:
        raise ValueError("Twój poprzedni wniosek nie został jeszcze rozpatrzony.")

    sql = text("""
        INSERT INTO applications (send_date, status, account_id, type)
        VALUES (NOW(), 'PENDING', :account_id, :type)
        RETURNING id;
    """)

    try:
        result = db.session.execute(sql, {"account_id": account_id, "type": target_role})
        application_id = result.scalar()
        db.session.commit()
        return application_id
    except Exception as e:
        db.session.rollback()
        raise e



def set_status(data):
    sql = text("""
        SELECT handle_application(:application_id, :new_role, :status);
    """)

    db.session.execute(sql, data)
    db.session.commit()
    return {"status": "ok"}



def get_applications_by_user_id(account_id):
    sql = text("""
        SELECT * FROM applications WHERE account_id = :account_id
    """)
    result = db.session.execute(sql, {'account_id': account_id})
    return [dict(row) for row in result.mappings().all()]



