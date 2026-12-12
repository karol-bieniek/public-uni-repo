from flask import Blueprint, jsonify, request
from ..services.account_service import *

account_bp = Blueprint('account_bp', __name__)

@account_bp.route('/accounts', methods=['GET'])
def list_users():
    accounts = get_all_accounts()
    return jsonify(accounts), 200


@account_bp.route('/accounts', methods=['POST'])
def add_user():
    data = request.get_json()
    new_account = add_account(data)
    return jsonify(new_account), 201


@account_bp.route('/accounts/promote', methods=['PATCH'])
def update_role():
    data = request.get_json()
    account = set_role(data)
    return jsonify(account), 202


@account_bp.route('/accounts/<int:account_id>', methods=['GET'])
def get_account_endpoint(account_id: int):
    account = get_user_by_id(account_id)
    if account:
        return jsonify(account), 200

    return jsonify({"error": "Account not found"}), 404

@account_bp.route('/accounts/exclude/<int:account_id>', methods=['GET'])
def get_accounts_exclude(account_id: int):
    accounts = get_account_exclude(account_id)
    return jsonify(accounts), 200


@account_bp.route('/accounts/<account_id>', methods=["DELETE"])
def del_account(account_id):
    return deleate_account(account_id), 202


@account_bp.route('/accounts/name/<account_id>', methods=["GET"])
def get_username(account_id):
    return jsonify(get_username_by_id(account_id)), 200

@account_bp.route('/accounts/login', methods=['POST'])
def login():

    data = request.get_json()

    response, status = login_account(data)

    return jsonify(response), status


@account_bp.route('/accounts/patch/<account_id>', methods=['PATCH'])
def update_user_data_endpoint(account_id):

    userData = request.get_json()

    response, status = update_user_data(account_id, userData)

    return jsonify(response), status

@account_bp.route('/accounts/<int:account_id>/exp', methods=['PATCH'])
def add_experience(account_id):
    data = request.get_json()

    if not data:
        return jsonify({"error": "Missing amount"}), 400

    amount = data.get("amount", data.get("exp"))

    if amount is None:
        return jsonify({"error": "Missing amount"}), 400

    response, status = add_exp(account_id, amount)

    return jsonify(response), status

@account_bp.route('/accounts/<int:account_id>/exp', methods=['GET'])
def get_experience(account_id):
    response, status = get_exp_and_level(account_id)
    return jsonify(response), status

