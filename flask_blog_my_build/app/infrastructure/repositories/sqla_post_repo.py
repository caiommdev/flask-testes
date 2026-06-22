from app.extensions import db
from app.domain.post import Post
from app.infrastructure.orm.post_orm import PostORM


class SQLAPostRepository:
    @staticmethod
    def _to_domain(row: PostORM) -> Post:
        return Post(
            id=row.id,
            title=row.title,
            body=row.body,
            author_id=row.author_id,
            created_at=row.created_at,
            updated_at=row.updated_at,
        )

    def find_all(self) -> list[Post]:
        rows = (
            db.session.execute(db.select(PostORM).order_by(PostORM.created_at.desc()))
            .scalars()
            .all()
        )
        return [self._to_domain(r) for r in rows]

    def find_by_id(self, post_id: int) -> Post | None:
        row = db.session.get(PostORM, post_id)
        return self._to_domain(row) if row else None

    def save(self, entity: Post) -> Post:
        row = PostORM(
            title=entity.title,
            body=entity.body,
            author_id=entity.author_id,
        )
        db.session.add(row)
        db.session.commit()
        db.session.refresh(row)
        entity.id = row.id
        entity.created_at = row.created_at
        entity.updated_at = row.updated_at
        return entity

    def delete(self, entity: Post) -> None:
        row = db.session.get(PostORM, entity.id)
        if row:
            db.session.delete(row)
            db.session.commit()
