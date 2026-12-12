from sqlalchemy import text
from app import db

def get_posts():
    result = db.session.execute(text("""
        SELECT 
            m.id, 
            m.message, 
            m.created_at, 
            m.sender_id,
            u.username
        FROM forum_messages m
        LEFT JOIN account u ON m.sender_id = u.id
        WHERE m.parent_id IS NULL
        ORDER BY m.created_at DESC
    """))

    return [dict(row) for row in result.mappings().all()]

def create_post(data):
    result = db.session.execute(text("""
        INSERT INTO forum_messages (sender_id, message)
        VALUES (:sender_id, :message)
        RETURNING id
    """), data)

    db.session.commit()

    return {"post_id": result.scalar()}

def create_reply(data):
    result = db.session.execute(text("""
        INSERT INTO forum_messages (sender_id, parent_id, message)
        VALUES (:sender_id, :parent_id, :message)
        RETURNING id
    """), data)

    db.session.commit()

    return {"reply_id": result.scalar()}

def get_replies(post_id):
    result = db.session.execute(text("""
        SELECT 
            m.id, 
            m.message, 
            m.created_at, 
            m.sender_id,
            u.username
        FROM forum_messages m
        LEFT JOIN account u ON m.sender_id = u.id
        WHERE m.parent_id = :post_id
        ORDER BY m.created_at ASC
    """), {"post_id": post_id})

    return [dict(row) for row in result.mappings().all()]