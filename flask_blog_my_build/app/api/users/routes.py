from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from marshmallow import ValidationError

from .schemas import UserCreateSchema, UserResponseSchema
from app.infrastructure.repositories.sqla_user_repo import SQLAUserRepository
from app.application.services.user_service import UserService

users_bp = Blueprint("users", __name__, url_prefix="/users")

_create_schema = UserCreateSchema()
_response_schema = UserResponseSchema()


def _make_service() -> UserService:
    return UserService(user_repo=SQLAUserRepository())


@users_bp.post("/")
def create_user():
    try:
        data = _create_schema.load(request.get_json())
    except ValidationError as e:
        return jsonify({"errors": e.messages}), 422

    try:
        user = _make_service().create_user(**data)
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
        token = _make_service().authenticate(**data)
    except ValueError as e:
        return jsonify({"error": str(e)}), 401

    return jsonify({"access_token": token}), 200


@users_bp.get("/me")
@jwt_required()
def get_me():
    try:
        user = _make_service().get_by_id(int(get_jwt_identity()))
    except KeyError:
        return jsonify({"error": "User not found"}), 404
    return jsonify(_response_schema.dump(user)), 200
