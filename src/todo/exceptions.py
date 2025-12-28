"""Custom exceptions for the Todo application."""


class TaskNotFoundError(KeyError):
    """Raised when a task ID is not found in storage."""

    def __init__(self, task_id: int) -> None:
        self.task_id = task_id
        super().__init__(f"Task with ID {task_id} not found")


class InvalidTaskInputError(ValueError):
    """Raised when user input is invalid."""

    pass
