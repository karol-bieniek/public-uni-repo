from flask import Blueprint, jsonify, request, current_app
from ..services.components_service import *
from werkzeug.utils import secure_filename
import os
import time

component_bp = Blueprint('component_bp', __name__)

@component_bp.route('/component', methods=['GET'])
def list_lessons():
    lessons = get_all_components()
    return jsonify(lessons), 200

@component_bp.route('/component', methods=['POST'])
def add_courses():
    data = request.get_json()
    new_compoenent = add_components(data)
    return jsonify(new_compoenent), 201


@component_bp.route('/component/<component_id>', methods=["DELETE"])
def del_lesson(component_id):
    return remove_component(component_id), 202


@component_bp.route('/component/switch', methods=['PATCH'])
def switch():
    data = request.get_json()
    return switch_components(data), 201


@component_bp.route('/component/update', methods=['PATCH'])
def update():
    data = request.get_json()
    return update_component(data), 201


@component_bp.route('/upload-image', methods=['POST'])
def upload_image():
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400
    
    file = request.files['file']

    old_url = request.form.get('old_url')
    if old_url:
        try:
            old_filename = old_url.split('/')[-1]
            old_file_path = os.path.join(current_app.config['UPLOAD_FOLDER'], old_filename)
            
            if os.path.exists(old_file_path):
                os.remove(old_file_path)
                print(f"DEBUG: Deleted old image: {old_filename}")
        except Exception as e:
            print(f"DEBUG: Failed to delete old image: {e}")

    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400

    filename = secure_filename(file.filename)
    unique_filename = f"{int(time.time())}_{filename}"
    file_path = os.path.join(current_app.config['UPLOAD_FOLDER'], unique_filename)
    file.save(file_path)
    
    base_url = os.environ.get("BACKEND_URL", "http://127.0.0.1:5000").rstrip('/')
    image_url = f"{base_url}/static/uploads/{unique_filename}"
    return jsonify({"url": image_url}), 200