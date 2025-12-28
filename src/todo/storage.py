"""In-memory storage for tasks."""

from typing import Optional

from todo.models import Task
from todo.exceptions import TaskNotFoundError


class InMemoryStorage:
    """In-memory storage for tasks using a dictionary.

    Tasks are stored with their ID as the key, enabling O(1) lookup.
    IDs are assigned sequentially starting from 1.
    """

    def __init__(self) -> None:
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def add(self, task: Task) -> int:
        """Add a task and return its assigned ID.

        Args:
            task: The task to add (description must be set).

        Returns:
            The unique ID assigned to the task.
        """
        task.id = self._next_id
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task.id

    def get(self, task_id: int) -> Task:
        """Retrieve a task by ID.

        Args:
            task_id: The ID of the task to retrieve.

        Returns:
            The task with the given ID.

        Raises:
            TaskNotFoundError: If no task with the given ID exists.
        """
        if task_id not in self._tasks:
            raise TaskNotFoundError(task_id)
        return self._tasks[task_id]

    def get_all(self) -> list[Task]:
        """Return all tasks sorted by ID.

        Returns:
            List of all tasks in ID order (ascending).
        """
        return [self._tasks[i] for i in sorted(self._tasks.keys())]

    def update(self, task_id: int, description: str) -> None:
        """Update a task's description.

        Args:
            task_id: The ID of the task to update.
            description: The new description for the task.

        Raises:
            TaskNotFoundError: If no task with the given ID exists.
        """
        task = self.get(task_id)
        task.description = description

    def delete(self, task_id: int) -> None:
        """Delete a task by ID.

        Args:
            task_id: The ID of the task to delete.

        Raises:
            TaskNotFoundError: If no task with the given ID exists.
        """
        if task_id not in self._tasks:
            raise TaskNotFoundError(task_id)
        del self._tasks[task_id]

    def mark_complete(self, task_id: int) -> None:
        """Mark a task as complete.

        Args:
            task_id: The ID of the task to mark complete.

        Raises:
            TaskNotFoundError: If no task with the given ID exists.
        """
        task = self.get(task_id)
        task.is_complete = True

    def mark_incomplete(self, task_id: int) -> None:
        """Mark a task as incomplete.

        Args:
            task_id: The ID of the task to mark incomplete.

        Raises:
            TaskNotFoundError: If no task with the given ID exists.
        """
        task = self.get(task_id)
        task.is_complete = False

    @property
    def count(self) -> int:
        """Return the number of tasks currently stored."""
        return len(self._tasks)
