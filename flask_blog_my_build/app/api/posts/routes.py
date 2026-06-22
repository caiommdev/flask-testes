from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from marshmallow import ValidationError

from .schemas import PostCreateSchema, PostResponseSchema
from app.infrastructure.repositories.sqla_post_repo import SQLAPostRepository
from app.infrastructure.messaging.rabbitmq_publisher import RabbitMQPublisher
from app.application.services.posts_service import PostService

posts_bp = Blueprint("posts", __name__, url_prefix="/posts")

_create_schema = PostCreateSchema()
_response_schema = PostResponseSchema()
_list_schema = PostResponseSchema(many=True)


def _make_service() -> PostService:
    return PostService(
        post_repo=SQLAPostRepository(),
        publisher=RabbitMQPublisher(),
    )


@posts_bp.get("/")
def list_posts():
    posts = _make_service().list_posts()
    return jsonify(_list_schema.dump(posts)), 200


@posts_bp.get("/<int:post_id>")
def get_post(post_id: int):
    try:
        post = _make_service().get_post(post_id)
    except KeyError:
        return jsonify({"error": "Post not found"}), 404
    return jsonify(_response_schema.dump(post)), 200


@posts_bp.post("/")
@jwt_required()
def create_post():
    try:
        data = _create_schema.load(request.get_json())
    except ValidationError as e:
        return jsonify({"errors": e.messages}), 422

    post = _make_service().create_post(**data, author_id=int(get_jwt_identity()))
    return jsonify(_response_schema.dump(post)), 201


@posts_bp.delete("/<int:post_id>")
@jwt_required()
def delete_post(post_id: int):
    try:
        _make_service().delete_post(post_id, author_id=int(get_jwt_identity()))
    except KeyError:
        return jsonify({"error": "Post not found"}), 404
    except PermissionError as e:
        return jsonify({"error": str(e)}), 403

    return "", 204
