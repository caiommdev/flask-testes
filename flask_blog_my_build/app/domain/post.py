from dataclasses import dataclass, field
from datetime import datetime, timezone


@dataclass
class Post:
    title: str
    body: str
    author_id: int
    id: int | None = field(default=None)
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
