from sqlalchemy import text
from app import db

def get_all_components():
    result = db.session.execute(text("SELECT * FROM components;"))
    return [dict(row) for row in result.mappings().all()]

def add_components(data):
    result = db.session.execute(text(
        "SELECT component_id, quiz_id FROM add_component(:type, :lesson_id)"),
        data
    ).mappings().first()
    
    db.session.commit()
    
    return {
        "component_id": result["component_id"],
        "quiz_id": result["quiz_id"]
    }
def update_component(data):
    db.session.execute(text(
        "SELECT * FROM update_component(:content, :component_id)"),
        data
    )
    db.session.commit()
    return {"status": "ok"}


def remove_component(component_id):
    db.session.execute(text(
        "DELETE FROM components WHERE id = :component_id"),
        {"component_id": component_id}
    )
    db.session.commit()
    return {"status": "ok"}


def switch_components(data):
    db.session.execute(text(
        "SELECT * FROM switch_components(:component_id_1, :component_id_2)"),
        data
    )
    result = db.session.commit()
    return {"status": "ok"}
