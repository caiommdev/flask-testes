from datetime import datetime, timezone

from app.extensions import db


class UserORM(db.Model):  # type: ignore[name-defined]
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(256), nullable=False)
    created_at = db.Column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    posts = db.relationship("PostORM", back_populates="author", lazy="select")

    def __repr__(self) -> str:
        return f"<UserORM {self.email}>"
