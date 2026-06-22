from app.extensions import db
from app.models.post import Post
from app.messaging.publisher import publish_event


class PostService:
    @staticmethod
    def create_post(title: str, body: str, author_id: int) -> Post:
        post = Post(title=title, body=body, author_id=author_id)
        db.session.add(post)
        db.session.commit()

        publish_event(
            exchange="post.events",
            routing_key="post.created",
            payload={"post_id": post.id, "author_id": author_id, "title": title},
        )

        return post

    @staticmethod
    def list_posts() -> list[Post]:
        return Post.query.order_by(Post.created_at.desc()).all()

    @staticmethod
    def get_post(post_id: int) -> Post:
        return db.get_or_404(Post, post_id)

    @staticmethod
    def delete_post(post_id: int, author_id: int) -> None:
        post = db.get_or_404(Post, post_id)
        if post.author_id != author_id:
            raise PermissionError("You can only delete your own posts")
        db.session.delete(post)
        db.session.commit()
