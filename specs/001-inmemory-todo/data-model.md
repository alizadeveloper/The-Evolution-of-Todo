# Data Model: Phase I - In-Memory Todo Console Application

**Phase**: 1 - Design
**Date**: 2025-12-28
**Feature**: 001-inmemory-todo

## Task Entity

### Definition

```python
from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

@dataclass
class Task:
    """Represents a single task in the todo application."""
    description: str
    is_complete: bool = False
    created_at: datetime = field(default_factory=datetime.now)
    id: Optional[int] = None  # Assigned by storage layer
```

### Field Specifications

| Field | Type | Default | Constraints | Description |
|-------|------|---------|-------------|-------------|
| `id` | `Optional[int]` | `None` | Positive integer, unique | Unique identifier; assigned by storage |
| `description` | `str` | N/A | Non-empty, max 10,000 chars | The task text |
| `is_complete` | `bool` | `False` | N/A | Completion status |
| `created_at` | `datetime` | `datetime.now()` | Read-only after creation | Timestamp of task creation |

### Constraints

1. **ID Constraint**: Each task must have a unique positive integer ID
2. **Description Constraint**: Must be non-empty string (validation in CLI layer)
3. **Immutability**: `created_at` is set once at creation time
4. **Optional ID**: ID is `None` until assigned by storage layer

### Validation Rules

| Operation | Validation | Error |
|-----------|------------|-------|
| Create task | Description must be non-empty | `ValueError` |
| Update task | Description must be non-empty | `ValueError` |
| Any operation | Task ID must exist in storage | `KeyError` |

## Storage Layer

### InMemoryStorage Class

```python
from dataclasses import dataclass
from datetime import datetime
from typing import Optional

class InMemoryStorage:
    """In-memory storage for tasks."""

    def __init__(self):
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def add(self, task: Task) -> int:
        """Add a task and return its assigned ID."""
        task.id = self._next_id
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task.id

    def get(self, task_id: int) -> Task:
        """Retrieve a task by ID."""
        if task_id not in self._tasks:
            raise KeyError(f"Task with ID {task_id} not found")
        return self._tasks[task_id]

    def get_all(self) -> list[Task]:
        """Return all tasks sorted by ID."""
        return [self._tasks[i] for i in sorted(self._tasks.keys())]

    def update(self, task_id: int, description: str) -> None:
        """Update a task's description."""
        task = self.get(task_id)
        task.description = description

    def delete(self, task_id: int) -> None:
        """Delete a task by ID."""
        if task_id not in self._tasks:
            raise KeyError(f"Task with ID {task_id} not found")
        del self._tasks[task_id]

    def mark_complete(self, task_id: int) -> None:
        """Mark a task as complete."""
        task = self.get(task_id)
        task.is_complete = True

    def mark_incomplete(self, task_id: int) -> None:
        """Mark a task as incomplete."""
        task = self.get(task_id)
        task.is_complete = False

    @property
    def count(self) -> int:
        """Return the number of tasks."""
        return len(self._tasks)
```

### Storage Operations

| Method | Parameters | Returns | Raises | Complexity |
|--------|------------|---------|--------|------------|
| `add` | `Task` | `int` (assigned ID) | N/A | O(1) |
| `get` | `int` (task_id) | `Task` | `KeyError` if not found | O(1) |
| `get_all` | None | `list[Task]` | N/A | O(n) |
| `update` | `int`, `str` | None | `KeyError` if not found | O(1) |
| `delete` | `int` (task_id) | None | `KeyError` if not found | O(1) |
| `mark_complete` | `int` (task_id) | None | `KeyError` if not found | O(1) |
| `mark_incomplete` | `int` (task_id) | None | `KeyError` if not found | O(1) |

## Error Types

### Custom Exceptions

```python
class TaskNotFoundError(KeyError):
    """Raised when a task ID is not found in storage."""
    pass


class InvalidTaskInputError(ValueError):
    """Raised when user input is invalid."""
    pass
```

### Error Handling Flow

```
User Input
    ↓
Validate format (numeric ID, non-empty description)
    ↓
If invalid: Raise InvalidTaskInputError → User sees error message
    ↓
Call storage operation
    ↓
If task not found: Raise TaskNotFoundError → User sees error message
    ↓
Success: Display confirmation
```

## Display Format

### Task List View

```
=== Todo Application ===

1. [ ] Buy groceries
2. [x] Call mom (completed)
3. [ ] Finish report

Total: 3 tasks
```

### Task Display Details

| Status | Prefix | Meaning |
|--------|--------|---------|
| Incomplete | `[ ]` | Task not yet done |
| Complete | `[x]` | Task completed |

## Entity Relationships

```
InMemoryStorage
    ↓ contains
Task (0..*) - each task has one storage
```

- Storage owns the ID assignment logic
- Task is a pure data container (no business logic)
- CLI layer handles validation and user interaction

## Validation Integration

### CLI Layer Validation (Before Storage)

```python
def validate_description(description: str) -> None:
    if not description or not description.strip():
        raise InvalidTaskInputError("Task description cannot be empty")
    if len(description) > 10000:
        raise InvalidTaskInputError("Task description is too long")


def validate_task_id(value: str) -> int:
    try:
        task_id = int(value)
        if task_id <= 0:
            raise InvalidTaskInputError("Task ID must be a positive number")
        return task_id
    except ValueError:
        raise InvalidTaskInputError("Please enter a valid number")
```

### Storage Layer Validation (After Input)

```python
def get(self, task_id: int) -> Task:
    if task_id not in self._tasks:
        raise TaskNotFoundError(f"Task with ID {task_id} not found")
    return self._tasks[task_id]
```
