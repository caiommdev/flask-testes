from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token

from app.domain.user import User
from app.domain.ports.user_repository import IUserRepository


class UserService:
    def __init__(self, user_repo: IUserRepository) -> None:
        self._repo = user_repo

    def create_user(self, email: str, password: str) -> User:
        if self._repo.find_by_email(email) is not None:
            raise ValueError("Email already registered")
        user = User(email=email, password_hash=generate_password_hash(password))
        return self._repo.save(user)

    def authenticate(self, email: str, password: str) -> str:
        user = self._repo.find_by_email(email)
        if user is None or not check_password_hash(user.password_hash, password):
            raise ValueError("Invalid credentials")
        return str(create_access_token(identity=str(user.id)))

    def get_by_id(self, user_id: int) -> User:
        user = self._repo.find_by_id(user_id)
        if user is None:
            raise KeyError(f"User {user_id} not found")
        return user
