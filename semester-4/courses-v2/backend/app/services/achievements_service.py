from sqlalchemy import text
from app import db
from datetime import datetime


# --------------------------------------------------
# GET ALL ACHIEVEMENTS
# --------------------------------------------------
def get_all_achievements():
    sql = text("SELECT * FROM achievement;")
    result = db.session.execute(sql)
    return [dict(row) for row in result.mappings().all()]


# --------------------------------------------------
# GET USER ACHIEVEMENTS
# --------------------------------------------------
def get_user_achievements(account_id):
    sql = text("""
        SELECT *
        FROM account_achievement
        WHERE account_id = :account_id;
    """)

    result = db.session.execute(sql, {"account_id": account_id})
    return [dict(row) for row in result.mappings().all()]


# --------------------------------------------------
# INIT USER ACHIEVEMENTS (po rejestracji)
# --------------------------------------------------
def init_user_achievements(account_id):
    sql = text("""
        INSERT INTO account_achievement (
            account_id,
            achievement_id,
            metric_val,
            status,
            unlocked_at
        )
        SELECT
            :account_id,
            id,
            0,
            'IN_PROGRESS',
            NULL
        FROM achievement;
    """)

    db.session.execute(sql, {"account_id": account_id})
    db.session.commit()

    return {"status": "initialized"}, 201


# --------------------------------------------------
# UPDATE PROGRESS + AUTO UNLOCK
# --------------------------------------------------
def update_progress(data, mode="increment"):
    account_id = data["account_id"]
    achievement_id = data["achievement_id"]
    delta = data.get("delta", 1)

    # pobierz aktualny stan usera
    sql = text("""
        SELECT *
        FROM account_achievement
        WHERE account_id = :account_id
          AND achievement_id = :achievement_id;
    """)

    result = db.session.execute(sql, {
        "account_id": account_id,
        "achievement_id": achievement_id
    })

    row = result.mappings().fetchone()

    if not row:
        db.session.execute(text("""
            INSERT INTO account_achievement (
                account_id,
                achievement_id,
                metric_val,
                status,
                unlocked_at
            )
            VALUES (
                :account_id,
                :achievement_id,
                0,
                'LOCKED',
                NULL
            );
        """), {
            "account_id": account_id,
            "achievement_id": achievement_id
        })

        db.session.commit()

        row = {
            "metric_val": 0,
            "status": "LOCKED"
        }

    # pobierz required_val
    ach = db.session.execute(text("""
        SELECT required_val
        FROM achievement
        WHERE id = :achievement_id;
    """), {
        "achievement_id": achievement_id
    }).fetchone()

    required_val = ach.required_val
    current_val = row["metric_val"]

    # wylicz nową wartość
    if mode == "increment":
        new_val = min(current_val + delta, required_val)

    elif mode == "set":
        new_val = min(delta, required_val)

    else:
        raise ValueError("mode musi być 'increment' albo 'set'")

    # ustal status
    if new_val >= required_val:
        status = "UNLOCKED"
        unlocked_at = datetime.utcnow()
    elif new_val > 0:
        status = "IN_PROGRESS"
        unlocked_at = None
    else:
        status = "LOCKED"
        unlocked_at = None

    # update
    db.session.execute(text("""
        UPDATE account_achievement
        SET metric_val = :metric_val,
            status = :status,
            unlocked_at = COALESCE(unlocked_at, :unlocked_at)
        WHERE account_id = :account_id
          AND achievement_id = :achievement_id;
    """), {
        "metric_val": new_val,
        "status": status,
        "unlocked_at": unlocked_at,
        "account_id": account_id,
        "achievement_id": achievement_id
    })

    db.session.commit()

    return {
        "account_id": account_id,
        "achievement_id": achievement_id,
        "metric_val": new_val,
        "status": status
    }