from sqlalchemy import text
from app import db

from .achievements_service import init_user_achievements, update_progress
from werkzeug.security import generate_password_hash, check_password_hash


def get_all_accounts():
    result = db.session.execute(text("SELECT * FROM account;"))
    return [dict(row) for row in result.mappings().all()]


def add_account(data):

    # check username
    existing_username = db.session.execute(
        text("SELECT id FROM account WHERE username = :username"),
        {"username": data["username"]}
    ).fetchone()

    if existing_username:
        return {"error": "Username already exists"}, 400

    # check email
    existing_email = db.session.execute(
        text("SELECT id FROM account WHERE email = :email"),
        {"email": data["email"]}
    ).fetchone()

    if existing_email:
        return {"error": "Email already exists"}, 400
    
    data["password"] = generate_password_hash(data["password"])

    try:
        sql = text("""
            INSERT INTO account (username, password, email, exp, lvl, role, data)
            VALUES (:username, :password, :email, 0, 1, 'USER', NOW())
            RETURNING id;
        """)

        result = db.session.execute(sql, data)
        account_id = result.scalar()
        init_user_achievements(account_id)

        db.session.commit()

        return {"account_id": account_id}, 201


    except Exception as e:
        db.session.rollback()
        return {"error": "Server error"}, 500


def set_role(data):
    sql = text("""
        UPDATE account SET role = :role WHERE id = :account_id;
    """)

    result = db.session.execute(sql, data) # account_id & role
    db.session.commit()
    return {"updated": result.rowcount}


def get_user_by_id(account_id):
    sql = text("SELECT * FROM account WHERE id = :account_id;")
    result = db.session.execute(sql, {"account_id": account_id})
    row = result.mappings().fetchone()

    if row:
        return dict(row)

    return None


def deleate_account(account_id):
    db.session.execute(text(
        "DELETE FROM account WHERE id = :account_id"),
        {"account_id": account_id}
    )
    db.session.commit()
    return {"status": "ok"}


def get_username_by_id(account_id):
    sql = text("SELECT username FROM account WHERE id = :account_id;")
    result = db.session.execute(sql, {"account_id": account_id})
    row = result.mappings().fetchone()

    if row:
        return dict(row)

    return None

def login_account(data):
    # KROK 1: Szukamy użytkownika tylko po adresie e-mail
    sql = text("""
        SELECT * FROM account
        WHERE email = :email;
    """)

    result = db.session.execute(sql, {"email": data["email"]})
    user = result.mappings().fetchone()

    # KROK 2: Jeśli użytkownik istnieje, bezpiecznie porównujemy hasła
    if user and check_password_hash(user["password"], data["password"]):
        user_dict = dict(user)

        # Bezpieczeństwo: usuwamy hasz hasła ze zwracanego słownika użytkownika
        if "password" in user_dict:
            del user_dict["password"]

        try:
            update_progress({
                "account_id": user_dict["id"],
                "achievement_id": 1,
                "delta": 1
            })
        except Exception as e:
            print("Achievement error:", e)

        return {
            "message": "Login successful",
            "user": user_dict
        }, 200

    return {
        "error": "Invalid email or password"
    }, 401


def update_user_data(account_id, userData):
    current_user = db.session.execute(
        text("SELECT username, email, password FROM account WHERE id = :account_id"),
        {"account_id": account_id}
    ).fetchone()

    if not current_user:
        return {"error": "User not found"}, 404

    updates = []
    sql_params = {"account_id": account_id}

    if "username" in userData and userData["username"] != current_user.username:
        conflict = db.session.execute(
            text("SELECT id FROM account WHERE username = :username AND id != :account_id"),
            {"username": userData["username"], "account_id": account_id}
        ).fetchone()

        if conflict:
            return {"error": "Ta nazwa użytkownika jest już zajęta"}, 400

        updates.append("username = :username")
        sql_params["username"] = userData["username"]


    if "email" in userData and userData["email"] != current_user.email:
        conflict = db.session.execute(
            text("SELECT id FROM account WHERE email = :email AND id != :account_id"),
            {"email": userData["email"], "account_id": account_id}
        ).fetchone()

        if conflict:
            return {"error": "Ten adres e-mail jest już przypisany do innego konta"}, 400

        updates.append("email = :email")
        sql_params["email"] = userData["email"]


    if "password" in userData and userData["password"]:
        if not check_password_hash(current_user.password, userData["password"]):
            updates.append("password = :password")
            sql_params["password"] = generate_password_hash(userData["password"])

    if updates:
        sql_update = text(f"UPDATE account SET {', '.join(updates)} WHERE id = :account_id")
        db.session.execute(sql_update, sql_params)
        db.session.commit()

    updated = db.session.execute(
        text("SELECT id, username, email FROM account WHERE id = :account_id"),
        {"account_id": account_id}
    ).fetchone()

    return {
        "id": updated.id,
        "name": updated.username,
        "email": updated.email
    }, 200


def get_account_exclude(account_id):
    sql = text("SELECT id, username, email, role, lvl, imageurl FROM account WHERE id != :account_id;")
    result = db.session.execute(sql, {"account_id": account_id})
    return [dict(row) for row in result.mappings().all()]

from sqlalchemy import text
from app import db


def add_exp(account_id, amount):
    try:
        amount = int(amount)
    except (TypeError, ValueError):
        return {"error": "Invalid amount"}, 400

    user = db.session.execute(
        text("SELECT exp, lvl FROM account WHERE id = :id"),
        {"id": account_id}
    ).fetchone()

    if not user:
        return {"error": "User not found"}, 404

    if amount <= 0:
        return {
            "account_id": account_id,
            "exp": user.exp,
            "lvl": user.lvl
        }, 200

    exp = user.exp + amount
    lvl = user.lvl

    # prosty system levelowania
    while exp >= lvl * 100:
        exp -= lvl * 100
        lvl += 1

    db.session.execute(
        text("""
            UPDATE account
            SET exp = :exp,
                lvl = :lvl
            WHERE id = :id
        """),
        {
            "exp": exp,
            "lvl": lvl,
            "id": account_id
        }
    )

    db.session.commit()
    try:
        for achievement_id in [18, 19, 20]:
            update_progress({
                "account_id": account_id,
                "achievement_id": achievement_id,
                "delta": exp
            }, mode='set')
        for achievement_id in [21, 22, 23]:
            update_progress({
                "account_id": account_id,
                "achievement_id": achievement_id,
                "delta": lvl
            }, mode='set')
        for achievement_id in [3, 4,5,6,7]:
            update_progress({
                "account_id": account_id,
                "achievement_id": achievement_id,
                "delta": exp
            }, mode='set')
    except Exception as e:
        print("Achievement error:", e)
    db.session.commit()
    return {
        "account_id": account_id,
        "exp": exp,
        "lvl": lvl
    }, 200

def get_exp_and_level(account_id):
    user = db.session.execute(
        text("SELECT exp, lvl FROM account WHERE id = :id"),
        {"id": account_id}
    ).fetchone()

    if not user:
        return {"error": "User not found"}, 404

    return {
        "account_id": account_id,
        "exp": user.exp,
        "lvl": user.lvl
    }, 200