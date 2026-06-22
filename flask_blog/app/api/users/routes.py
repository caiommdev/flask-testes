from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from marshmallow import ValidationError
from .schemas import UserCreateSchema, UserResponseSchema
from .service import UserService

users_bp = Blueprint("users", __name__, url_prefix="/users")

_create_schema = UserCreateSchema()
_response_schema = UserResponseSchema()


@users_bp.post("/")
def create_user():
    try:
        data = _create_schema.load(request.get_json())
    except ValidationError as e:
        return jsonify({"errors": e.messages}), 422

    try:
        user = UserService.create_user(**data)
    except ValueError as e:
        return jsonify({"error": str(e)}), 409

    return jsonify(_response_schema.dump(user)), 201


@users_bp.post("/login")
def login():
    try:
        data = _create_schema.load(request.get_json())
    except ValidationError as e:
        return jsonify({"errors": e.messages}), 422

    try:
        token = UserService.authenticate(**data)
    except ValueError as e:
        return jsonify({"error": str(e)}), 401

    return jsonify({"access_token": token}), 200


@users_bp.get("/me")
@jwt_required()
def get_me():
    user = UserService.get_by_id(int(get_jwt_identity()))
    return jsonify(_response_schema.dump(user)), 200
