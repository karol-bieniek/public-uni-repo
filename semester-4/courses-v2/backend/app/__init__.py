from flask import Flask
from flask_cors import CORS
from .config import Config
from flask_sqlalchemy import SQLAlchemy
import os

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    cors_origins = [o.strip() for o in os.environ.get("CORS_ORIGINS", "http://localhost:5173").split(",") if o.strip()]
    CORS(app, origins=cors_origins)
    app.config.from_object(Config)

    app.config['UPLOAD_FOLDER'] = os.path.join(app.root_path, 'static', 'uploads')
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)


    db.init_app(app)

    from .routes.account import account_bp
    app.register_blueprint(account_bp)

    from .routes.courses import courses_bp
    app.register_blueprint(courses_bp)

    from .routes.subjects import subject_bp
    app.register_blueprint(subject_bp)

    from .routes.lessons import lesson_bp
    app.register_blueprint(lesson_bp)

    # register comments routes
    from .routes.comment import comments_bp
    app.register_blueprint(comments_bp)

    from .routes.component import component_bp
    app.register_blueprint(component_bp)

    from .routes.forum_message import forum_bp
    app.register_blueprint(forum_bp, url_prefix='/forum')

    from .routes.quiz import quiz_bp
    app.register_blueprint(quiz_bp)

    from .routes.applications import application_bp
    app.register_blueprint(application_bp)

    from .routes.statistics import statistics_bp
    app.register_blueprint(statistics_bp)

    from .routes.achievements import achievements_bp
    app.register_blueprint(achievements_bp, url_prefix="/achievements")

    from .routes.chat_message import chat_bp
    app.register_blueprint(chat_bp, url_prefix='/chat')

    return app