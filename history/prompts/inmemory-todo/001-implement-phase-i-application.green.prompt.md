---
id: '001'
title: Implement Phase I Application
stage: green
date: '2025-12-28'
surface: agent
model: claude-sonnet-4-5-20250929
feature: inmemory-todo
branch: 001-inmemory-todo
user: human
command: /sp.implement
labels: [implementation,phase1,todo,console-app,python]
links:
  spec: specs/001-inmemory-todo/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - main.py
  - src/todo/__init__.py
  - src/todo/models.py
  - src/todo/storage.py
  - src/todo/exceptions.py
  - src/todo/cli.py
  - requirements.txt
  - .gitignore
  - specs/001-inmemory-todo/tasks.md
tests: []
---

## Prompt

/sp.implement Implement Phase I of the "Evolution of Todo" project.

Instructions:
- Implement all tasks defined in speckit.tasks
- Follow speckit.constitution strictly
- Follow the Phase I specification and plan exactly
- Generate a working Python console application
- Use only in-memory data structures
- Provide a menu-driven CLI interface
- Handle invalid input and error cases gracefully

Rules:
- Do NOT introduce new features
- Do NOT include databases, files, or web components
- Do NOT include future phase functionality
- Code must be clear, simple, and readable
- Python version: 3.13+

Output:
- Generate all required Python source files
- The application must run from the terminal
- The application must fully satisfy Phase I acceptance criteria

## Response snapshot

Implemented Phase I of the Evolution of Todo project with all 21 tasks completed:

**Phase 1: Setup**
- Created project structure (src/todo/, tests/unit/)
- Created requirements.txt (pytest for testing)
- Created .gitignore for Python project

**Phase 2: Foundational**
- Created exceptions.py with TaskNotFoundError and InvalidTaskInputError
- Created models.py with Task dataclass
- Created storage.py with InMemoryStorage class
- Created __init__.py exports

**Phase 3-7: User Stories**
- T008: add_task() - prompts for description, validates, adds task
- T009: display_tasks() - shows empty state or task list with status
- T010: update_task() - prompts for ID and new description, updates
- T011: delete_task() - prompts for ID, deletes task
- T012: mark_complete() - marks task as complete
- T013: mark_incomplete() - marks task as incomplete

**Phase 8: CLI Menu and Application Flow**
- T014: display_menu() - shows 7 menu options
- T015: handle_menu_choice() - routes user input to functions
- T016: run() - main application loop
- T017: main.py - entry point

**Phase 9: Polish**
- Validation functions (validate_task_id, validate_description) integrated into cli.py
- All error messages match CLI contracts specification

**Generated Files**:
- main.py (entry point)
- src/todo/__init__.py (package exports)
- src/todo/models.py (Task dataclass)
- src/todo/storage.py (InMemoryStorage class)
- src/todo/exceptions.py (custom exceptions)
- src/todo/cli.py (menu, validation, all user story functions)
- requirements.txt (pytest dependency)
- .gitignore (Python patterns)

## Outcome

- ✅ Impact: Phase I implementation complete - working Python console application
- 🧪 Tests: N/A (tests to be written in /sp.implement refactor phase)
- 📁 Files: main.py, src/todo/*.py, requirements.txt, .gitignore
- 🔁 Next prompts: Ready for /sp.implement refactor phase (write tests)
- 🧠 Reflection: All tasks from tasks.md implemented; validation functions integrated into cli.py; error handling follows specification; menu flow matches CLI contracts

## Evaluation notes (flywheel)

- Failure modes observed: N/A
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
