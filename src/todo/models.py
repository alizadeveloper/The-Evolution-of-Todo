"""Task data model for the Todo application."""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional


@dataclass
class Task:
    """Represents a single task in the todo application.

    Attributes:
        description: The task text description (non-empty).
        is_complete: Whether the task has been completed (default False).
        created_at: When the task was created (auto-set).
        id: Unique identifier (assigned by storage layer).
    """

    description: str
    is_complete: bool = False
    created_at: datetime = field(default_factory=datetime.now)
    id: Optional[int] = None
