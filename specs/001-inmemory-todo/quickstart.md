# Quickstart: Phase I - In-Memory Todo Console Application

**Phase**: 1 - Design
**Date**: 2025-12-28
**Feature**: 001-inmemory-todo

## Prerequisites

- Python 3.11 or higher
- pip (optional, for installing pytest)

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd todo-phase1
   ```

2. **Navigate to the project root**:
   ```bash
   cd todo-phase1
   ```

3. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

4. **Install dependencies** (if using pytest):
   ```bash
   pip install pytest
   ```

   Note: The application requires no external dependencies. pytest is only needed for running tests.

## Running the Application

From the project root:

```bash
python main.py
```

Expected output:
```
=== Todo Application ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Mark Task Incomplete
7. Exit
```

## Running Tests

From the project root:

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/unit/test_models.py
pytest tests/unit/test_storage.py
pytest tests/unit/test_cli.py

# Run with verbose output
pytest -v

# Run with coverage
pytest --cov=src/todo
```

## Project Structure

```
todo-phase1/
├── main.py                  # Application entry point
├── src/
│   └── todo/
│       ├── __init__.py      # Package initialization
│       ├── models.py        # Task dataclass
│       ├── storage.py       # In-memory storage
│       └── cli.py           # CLI interface
├── tests/
│   └── unit/
│       ├── test_models.py   # Task model tests
│       ├── test_storage.py  # Storage tests
│       └── test_cli.py      # CLI tests
├── specs/001-inmemory-todo/
│   ├── spec.md              # Feature specification
│   ├── plan.md              # Implementation plan
│   ├── research.md          # Research findings
│   ├── data-model.md        # Data model design
│   ├── quickstart.md        # This file
│   └── contracts/
│       └── cli-commands.md  # CLI contracts
├── requirements.txt         # Dependencies (empty or pytest only)
└── README.md                # Project documentation
```

## Development Workflow

1. **Review specifications**:
   - Read `specs/001-inmemory-todo/spec.md` for requirements
   - Read `specs/001-inmemory-todo/plan.md` for architecture
   - Read `specs/001-inmemory-todo/data-model.md` for data design

2. **Implement features**:
   - Start with `src/todo/models.py` (Task dataclass)
   - Then `src/todo/storage.py` (InMemoryStorage class)
   - Finally `src/todo/cli.py` (CLI interface)

3. **Test your implementation**:
   - Run `pytest` to verify all tests pass
   - Run the application manually to verify user experience

4. **Verify compliance**:
   - All tests pass
   - Matches CLI contracts in `contracts/cli-commands.md`
   - Follows clean architecture principles

## Common Tasks

### Adding a New Task

```python
from todo.storage import InMemoryStorage
from todo.models import Task

storage = InMemoryStorage()
task_id = storage.add(Task(description="My new task"))
```

### Listing All Tasks

```python
all_tasks = storage.get_all()
for task in all_tasks:
    status = "[x]" if task.is_complete else "[ ]"
    print(f"{task.id}. {status} {task.description}")
```

### Marking a Task Complete

```python
storage.mark_complete(task_id=1)
```

### Deleting a Task

```python
storage.delete(task_id=1)
```

## Troubleshooting

### "Python version not supported"
Ensure you have Python 3.11 or higher:
```bash
python --version
```

### Tests not found
Ensure you're in the project root and pytest is installed:
```bash
pytest tests/
```

### Module import errors
Ensure you're running from the project root and the virtual environment is activated:
```bash
source venv/bin/activate  # or venv\Scripts\activate on Windows
python -c "from todo.models import Task; print('Import successful')"
```
