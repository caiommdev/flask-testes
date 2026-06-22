from dataclasses import dataclass, field
from datetime import datetime, timezone


@dataclass
class User:
    email: str
    password_hash: str
    id: int | None = field(default=None)
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
