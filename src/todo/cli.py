# """Command-line interface for the Todo application."""

# from typing import Optional

# from todo.models import Task
# from todo.storage import InMemoryStorage
# from todo.exceptions import TaskNotFoundError, InvalidTaskInputError


# def validate_task_id(value: str) -> int:
#     """Validate and convert user input to a task ID.

#     Args:
#         value: The user input string.

#     Returns:
#         The validated task ID.

#     Raises:
#         InvalidTaskInputError: If input is not a valid positive integer.
#     """
#     try:
#         task_id = int(value)
#         if task_id <= 0:
#             raise InvalidTaskInputError("Task ID must be a positive number")
#         return task_id
#     except ValueError:
#         raise InvalidTaskInputError("Please enter a valid number")


# def validate_description(description: str) -> None:
#     """Validate that a task description is non-empty.

#     Args:
#         description: The description to validate.

#     Raises:
#         InvalidTaskInputError: If description is empty or whitespace only.
#     """
#     if not description or not description.strip():
#         raise InvalidTaskInputError("Task description cannot be empty")


# def add_task(storage: InMemoryStorage) -> None:
#     """Add a new task.

#     Prompts the user for a task description and adds it to storage.
#     """
#     description = input("Enter task description: ")
#     validate_description(description)
#     task = Task(description=description.strip())
#     task_id = storage.add(task)
#     print(f"Task added successfully (ID: {task_id})")


# def display_tasks(storage: InMemoryStorage) -> None:
#     """Display all tasks with their completion status.

#     Shows empty state message if no tasks exist,
#     otherwise lists all tasks in ID order.
#     """
#     tasks = storage.get_all()
#     print()
#     print("=== Todo Application ===")
#     print()

#     if not tasks:
#         print("No tasks yet. Add a task to get started!")
#     else:
#         for task in tasks:
#             if task.is_complete:
#                 print(f"{task.id}. [x] {task.description} (completed)")
#             else:
#                 print(f"{task.id}. [ ] {task.description}")

#     print()
#     print(f"Total: {storage.count} tasks")


# def update_task(storage: InMemoryStorage) -> None:
#     """Update an existing task's description.

#     Prompts for task ID and new description, then updates the task.
#     """
#     task_id_str = input("Enter task ID: ")
#     task_id = validate_task_id(task_id_str)

#     description = input("Enter new description: ")
#     validate_description(description)

#     try:
#         storage.update(task_id, description.strip())
#         print("Task updated successfully")
#     except TaskNotFoundError:
#         print(f"Error: Task with ID {task_id} not found")


# def delete_task(storage: InMemoryStorage) -> None:
#     """Delete a task by ID.

#     Prompts for task ID and removes the task from storage.
#     """
#     task_id_str = input("Enter task ID: ")
#     task_id = validate_task_id(task_id_str)

#     try:
#         storage.delete(task_id)
#         print("Task deleted successfully")
#     except TaskNotFoundError:
#         print(f"Error: Task with ID {task_id} not found")


# def mark_complete(storage: InMemoryStorage) -> None:
#     """Mark a task as complete.

#     Prompts for task ID and updates its completion status.
#     """
#     task_id_str = input("Enter task ID: ")
#     task_id = validate_task_id(task_id_str)

#     try:
#         storage.mark_complete(task_id)
#         print("Task marked as complete")
#     except TaskNotFoundError:
#         print(f"Error: Task with ID {task_id} not found")


# def mark_incomplete(storage: InMemoryStorage) -> None:
#     """Mark a task as incomplete.

#     Prompts for task ID and updates its completion status.
#     """
#     task_id_str = input("Enter task ID: ")
#     task_id = validate_task_id(task_id_str)

#     try:
#         storage.mark_incomplete(task_id)
#         print("Task marked as incomplete")
#     except TaskNotFoundError:
#         print(f"Error: Task with ID {task_id} not found")


# def display_menu() -> None:
#     """Display the main menu."""
#     print()
#     print("=== Todo Application ===")
#     print("1. Add Task")
#     print("2. View Tasks")
#     print("3. Update Task")
#     print("4. Delete Task")
#     print("5. Mark Task Complete")
#     print("6. Mark Task Incomplete")
#     print("7. Exit")


# def handle_menu_choice(choice: str, storage: InMemoryStorage) -> bool:
#     """Process the user's menu choice.

#     Args:
#         choice: The user's menu selection (1-7).
#         storage: The task storage instance.

#     Returns:
#         True if the user chose to exit, False otherwise.
#     """
#     if choice == "1":
#         add_task(storage)
#     elif choice == "2":
#         display_tasks(storage)
#     elif choice == "3":
#         update_task(storage)
#     elif choice == "4":
#         delete_task(storage)
#     elif choice == "5":
#         mark_complete(storage)
#     elif choice == "6":
#         mark_incomplete(storage)
#     elif choice == "7":
#         print("Goodbye!")
#         return True
#     else:
#         print("Please enter a number between 1 and 7")
#     return False


# def run() -> None:
#     """Run the main application loop.

#     Continuously displays the menu, processes user input,
#     and handles errors gracefully.
#     """
#     storage = InMemoryStorage()

#     while True:
#         try:
#             display_menu()
#             choice = input("\n> ").strip()
#             should_exit = handle_menu_choice(choice, storage)
#             if should_exit:
#                 break
#         except KeyboardInterrupt:
#             print("\nGoodbye!")
#             break
#         except Exception as e:
#             print(f"An unexpected error occurred: {e}")



"""Command-line interface for the Todo application."""

from typing import Optional

from .models import Task
from .storage import InMemoryStorage
from .exceptions import TaskNotFoundError, InvalidTaskInputError


def validate_task_id(value: str) -> int:
    try:
        task_id = int(value)
        if task_id <= 0:
            raise InvalidTaskInputError("Task ID must be a positive number")
        return task_id
    except ValueError:
        raise InvalidTaskInputError("Please enter a valid number")


def validate_description(description: str) -> None:
    if not description or not description.strip():
        raise InvalidTaskInputError("Task description cannot be empty")


def add_task(storage: InMemoryStorage) -> None:
    description = input("Enter task description: ")
    validate_description(description)
    task = Task(description=description.strip())
    task_id = storage.add(task)
    print(f"Task added successfully (ID: {task_id})")


def display_tasks(storage: InMemoryStorage) -> None:
    tasks = storage.get_all()
    print()
    print("=== Todo Application ===")
    print()

    if not tasks:
        print("No tasks yet. Add a task to get started!")
    else:
        for task in tasks:
            status = "[x]" if task.is_complete else "[ ]"
            print(f"{task.id}. {status} {task.description}")

    print()
    print(f"Total: {storage.count} tasks")


def update_task(storage: InMemoryStorage) -> None:
    task_id_str = input("Enter task ID: ")
    task_id = validate_task_id(task_id_str)

    description = input("Enter new description: ")
    validate_description(description)

    try:
        storage.update(task_id, description.strip())
        print("Task updated successfully")
    except TaskNotFoundError:
        print(f"Error: Task with ID {task_id} not found")


def delete_task(storage: InMemoryStorage) -> None:
    task_id_str = input("Enter task ID: ")
    task_id = validate_task_id(task_id_str)

    try:
        storage.delete(task_id)
        print("Task deleted successfully")
    except TaskNotFoundError:
        print(f"Error: Task with ID {task_id} not found")


def mark_complete(storage: InMemoryStorage) -> None:
    task_id_str = input("Enter task ID: ")
    task_id = validate_task_id(task_id_str)

    try:
        storage.mark_complete(task_id)
        print("Task marked as complete")
    except TaskNotFoundError:
        print(f"Error: Task with ID {task_id} not found")


def mark_incomplete(storage: InMemoryStorage) -> None:
    task_id_str = input("Enter task ID: ")
    task_id = validate_task_id(task_id_str)

    try:
        storage.mark_incomplete(task_id)
        print("Task marked as incomplete")
    except TaskNotFoundError:
        print(f"Error: Task with ID {task_id} not found")


def display_menu() -> None:
    print()
    print("=== Todo Application ===")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task Complete")
    print("6. Mark Task Incomplete")
    print("7. Exit")


def handle_menu_choice(choice: str, storage: InMemoryStorage) -> bool:
    if choice == "1":
        add_task(storage)
    elif choice == "2":
        display_tasks(storage)
    elif choice == "3":
        update_task(storage)
    elif choice == "4":
        delete_task(storage)
    elif choice == "5":
        mark_complete(storage)
    elif choice == "6":
        mark_incomplete(storage)
    elif choice == "7":
        print("Goodbye!")
        return True
    else:
        print("Please enter a number between 1 and 7")
    return False


def run() -> None:
    storage = InMemoryStorage()

    while True:
        try:
            display_menu()
            choice = input("\n> ").strip()
            should_exit = handle_menu_choice(choice, storage)
            if should_exit:
                break
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    run()

