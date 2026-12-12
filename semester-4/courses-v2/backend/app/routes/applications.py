from flask import Blueprint, jsonify, request
from ..services.application_service import *

application_bp = Blueprint('application_bp', __name__)

@application_bp.route('/application/pending', methods=['GET'])
def get_pending():
    applications = get_pending_applications()
    return jsonify(applications), 200


@application_bp.route('/application', methods=['POST'])
def add():
    data = request.get_json()
    print(f'Aplikacja: {data}')
    try:
        new_app_id = add_application(data)
        return jsonify({"application_id": new_app_id}), 201
    except ValueError as ve:
        return jsonify({"error": str(ve)}), 403
    except Exception as e:
        return jsonify({"error": "Wystąpił błąd serwera."}), 400


@application_bp.route('/application/status', methods=['PATCH'])
def set_app_status():
    data = request.get_json()
    account = set_status(data)
    return jsonify(account), 202


@application_bp.route('/application/get/<int:account_id>', methods=['GET'])
def get_applications_by_user_id_endpoint(account_id):
    try:
        applications = get_applications_by_user_id(account_id)
        return jsonify(applications), 200
    except Exception as e:
        print("BŁĄD:", str(e))
        return jsonify({'error': str(e)}), 500

