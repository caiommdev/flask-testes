from flask import Blueprint
from .users.routes import users_bp
from .posts.routes import posts_bp

api_bp = Blueprint("api", __name__)

api_bp.register_blueprint(users_bp)
api_bp.register_blueprint(posts_bp)
