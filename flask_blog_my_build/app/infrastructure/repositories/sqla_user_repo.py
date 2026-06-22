from app.extensions import db
from app.domain.user import User
from app.infrastructure.orm.user_orm import UserORM


class SQLAUserRepository:
    @staticmethod
    def _to_domain(row: UserORM) -> User:
        return User(
            id=row.id,
            email=row.email,
            password_hash=row.password_hash,
            created_at=row.created_at,
        )

    @staticmethod
    def _to_orm(entity: User) -> UserORM:
        return UserORM(
            email=entity.email,
            password_hash=entity.password_hash,
        )

    def find_by_email(self, email: str) -> User | None:
        row = db.session.execute(
            db.select(UserORM).filter_by(email=email)
        ).scalar_one_or_none()
        return self._to_domain(row) if row else None

    def find_by_id(self, user_id: int) -> User | None:
        row = db.session.get(UserORM, user_id)
        return self._to_domain(row) if row else None

    def save(self, entity: User) -> User:
        if entity.id is None:
            row = self._to_orm(entity)
            db.session.add(row)
            db.session.commit()
            db.session.refresh(row)
            entity.id = row.id
            entity.created_at = row.created_at
        else:
            existing = db.session.get(UserORM, entity.id)
            if existing is None:
                raise ValueError(f"User {entity.id} not found")
            existing.email = entity.email
            existing.password_hash = entity.password_hash
            db.session.commit()
        return entity
