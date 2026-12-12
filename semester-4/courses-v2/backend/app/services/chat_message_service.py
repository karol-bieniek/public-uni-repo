from sqlalchemy import text
from app import db

def get_chat_history(logged_id, chat_with_id):
    result = db.session.execute(text("""
        SELECT 
            m.id, 
            m.sender_id, 
            m.receiver_id, 
            m.message, 
            m.created_at,
            u.username AS sender_name
        FROM direct_messages m
        LEFT JOIN account u ON m.sender_id = u.id
        WHERE 
            (m.sender_id = :logged_id AND m.receiver_id = :chat_with_id)
            OR 
            (m.sender_id = :chat_with_id AND m.receiver_id = :logged_id)
        ORDER BY m.created_at ASC
    """), {"logged_id": logged_id, "chat_with_id": chat_with_id})

    return [dict(row) for row in result.mappings().all()]

def send_chat_message(data):
    result = db.session.execute(text("""
        INSERT INTO direct_messages (sender_id, receiver_id, message)
        VALUES (:sender_id, :receiver_id, :message)
        RETURNING id
    """), data)

    db.session.commit()
    return {"message_id": result.scalar()}

def get_active_chats(logged_id):
    result = db.session.execute(text("""
        SELECT DISTINCT u.id, u.username
        FROM account u
        JOIN direct_messages m ON (u.id = m.sender_id OR u.id = m.receiver_id)
        WHERE (m.sender_id = :logged_id OR m.receiver_id = :logged_id)
          AND u.id != :logged_id
    """), {"logged_id": logged_id})

    return [dict(row) for row in result.mappings().all()]

def get_all_users_except_me(logged_id):
    result = db.session.execute(text("""
        SELECT id, username 
        FROM account 
        WHERE id != :logged_id
        ORDER BY username ASC
    """), {"logged_id": logged_id})
    
    return [dict(row) for row in result.mappings().all()]