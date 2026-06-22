from app.extensions import db
from app.models.user import User
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token


class UserService:
    @staticmethod
    def create_user(email: str, password: str) -> User:
        if User.query.filter_by(email=email).first():
            raise ValueError("Email already registered")

        user = User(
            email=email,
            password_hash=generate_password_hash(password),
        )
        db.session.add(user)
        db.session.commit()
        return user

    @staticmethod
    def authenticate(email: str, password: str) -> str:
        user = User.query.filter_by(email=email).first()
        if not user or not check_password_hash(user.password_hash, password):
            raise ValueError("Invalid credentials")
        return create_access_token(identity=str(user.id))

    @staticmethod
    def get_by_id(user_id: int) -> User:
        return db.get_or_404(User, user_id)
