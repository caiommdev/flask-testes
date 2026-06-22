from app.domain.post import Post
from app.domain.ports.post_repository import IPostRepository
from app.infrastructure.messaging.rabbitmq_publisher import RabbitMQPublisher


class PostService:
    def __init__(self, post_repo: IPostRepository, publisher: RabbitMQPublisher) -> None:
        self._repo = post_repo
        self._publisher = publisher

    def create_post(self, title: str, body: str, author_id: int) -> Post:
        post = Post(title=title, body=body, author_id=author_id)
        post = self._repo.save(post)
        self._publisher.publish_event(
            exchange="post.events",
            routing_key="post.created",
            payload={"post_id": post.id, "author_id": author_id, "title": title},
        )
        return post

    def list_posts(self) -> list[Post]:
        return self._repo.find_all()

    def get_post(self, post_id: int) -> Post:
        post = self._repo.find_by_id(post_id)
        if post is None:
            raise KeyError(f"Post {post_id} not found")
        return post

    def delete_post(self, post_id: int, author_id: int) -> None:
        post = self.get_post(post_id)
        if post.author_id != author_id:
            raise PermissionError("You can only delete your own posts")
        self._repo.delete(post)
