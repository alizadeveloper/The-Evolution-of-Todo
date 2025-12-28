---
description: "Task list for Phase I In-Memory Todo Console Application"
---

# Tasks: Phase I - In-Memory Todo Console Application

**Input**: Design documents from `specs/001-inmemory-todo/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), data-model.md, contracts/cli-commands.md

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4, US5)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/todo/`, `tests/unit/` at repository root
- Main entry point: `main.py` at repository root

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create repository directory structure per plan.md
- [X] T002 Create requirements.txt (pytest only, standard library for app)
- [X] T003 [P] Create .gitignore for Python project

**Checkpoint**: Directory structure ready

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**CRITICAL**: No user story work can begin until this phase is complete

### Exception Classes

- [X] T004 Create custom exceptions in src/todo/exceptions.py
  - TaskNotFoundError (extends KeyError)
  - InvalidTaskInputError (extends ValueError)
  - Reference: data-model.md "Error Types" section

### Task Data Model

- [X] T005 [P] Create Task dataclass in src/todo/models.py
  - Fields: id (Optional[int]), description (str), is_complete (bool), created_at (datetime)
  - Reference: data-model.md "Task Entity" section
  - Preconditions: T004 complete

### In-Memory Storage

- [X] T006 [P] Create InMemoryStorage class in src/todo/storage.py
  - _tasks: dict[int, Task]
  - _next_id: int (starts at 1)
  - Methods: add(), get(), get_all(), update(), delete(), mark_complete(), mark_incomplete(), count
  - Reference: data-model.md "InMemoryStorage Class" section
  - Preconditions: T004, T005 complete

### Package Initialization

- [X] T007 [P] Create src/todo/__init__.py
  - Export: Task, InMemoryStorage, TaskNotFoundError, InvalidTaskInputError
  - Preconditions: T004, T005, T006 complete

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Add Task (Priority: P1) 🎯 MVP

**Goal**: Users can add new tasks with a description and receive confirmation

**Independent Test**: Launch app, select "Add Task", enter description, verify task appears in list

### Implementation for User Story 1

- [X] T008 [P] [US1] Implement add_task() function in src/todo/cli.py
  - Prompt: "Enter task description: "
  - Validate non-empty input
  - Call storage.add(Task(description))
  - Print: "Task added successfully (ID: X)"
  - Reference: contracts/cli-commands.md "CMD-001: Add Task"
  - Preconditions: T007 complete (need storage and exceptions)

**Checkpoint**: User Story 1 complete - users can add tasks

---

## Phase 4: User Story 2 - View Task List (Priority: P1)

**Goal**: Users can see all tasks with their current completion status

**Independent Test**: Add multiple tasks, select "View Tasks", verify all display correctly

### Implementation for User Story 2

- [X] T009 [P] [US2] Implement display_tasks() function in src/todo/cli.py
  - Get all tasks via storage.get_all()
  - Display empty state message or task list
  - Format: "1. [ ] description" or "2. [x] description (completed)"
  - Print: "Total: N tasks"
  - Reference: contracts/cli-commands.md "CMD-002: View Tasks"
  - Reference: data-model.md "Display Format" section
  - Preconditions: T007 complete (need Task and storage)

**Checkpoint**: User Story 2 complete - users can view task list

---

## Phase 5: User Story 3 - Update Task (Priority: P1)

**Goal**: Users can modify task descriptions by providing task ID and new description

**Independent Test**: Add task, view list to identify ID, update description, verify changes

### Implementation for User Story 3

- [X] T010 [P] [US3] Implement update_task() function in src/todo/cli.py
  - Prompt: "Enter task ID: "
  - Validate numeric input (raise InvalidTaskInputError if not)
  - Prompt: "Enter new description: "
  - Validate non-empty input
  - Call storage.update(task_id, description)
  - Print: "Task updated successfully"
  - Handle TaskNotFoundError for invalid ID
  - Reference: contracts/cli-commands.md "CMD-003: Update Task"
  - Preconditions: T007 complete (need storage and exceptions)

**Checkpoint**: User Story 3 complete - users can update tasks

---

## Phase 6: User Story 4 - Delete Task (Priority: P1)

**Goal**: Users can remove tasks by providing task ID

**Independent Test**: Add multiple tasks, delete one, verify it no longer appears

### Implementation for User Story 4

- [X] T011 [P] [US4] Implement delete_task() function in src/todo/cli.py
  - Prompt: "Enter task ID: "
  - Validate numeric input (raise InvalidTaskInputError if not)
  - Call storage.delete(task_id)
  - Print: "Task deleted successfully"
  - Handle TaskNotFoundError for invalid ID
  - Reference: contracts/cli-commands.md "CMD-004: Delete Task"
  - Preconditions: T007 complete (need storage and exceptions)

**Checkpoint**: User Story 4 complete - users can delete tasks

---

## Phase 7: User Story 5 - Mark Task Complete/Incomplete (Priority: P1)

**Goal**: Users can toggle task completion status

**Independent Test**: Add task, mark complete, verify status change, mark incomplete, verify status change

### Implementation for User Story 5

- [X] T012 [P] [US5] Implement mark_complete() function in src/todo/cli.py
  - Prompt: "Enter task ID: "
  - Validate numeric input
  - Call storage.mark_complete(task_id)
  - Print: "Task marked as complete"
  - Handle TaskNotFoundError for invalid ID
  - Reference: contracts/cli-commands.md "CMD-005: Mark Task Complete"
  - Preconditions: T007 complete

- [X] T013 [P] [US5] Implement mark_incomplete() function in src/todo/cli.py
  - Prompt: "Enter task ID: "
  - Validate numeric input
  - Call storage.mark_incomplete(task_id)
  - Print: "Task marked as incomplete"
  - Handle TaskNotFoundError for invalid ID
  - Reference: contracts/cli-commands.md "CMD-006: Mark Task Incomplete"
  - Preconditions: T007 complete

**Checkpoint**: User Story 5 complete - users can toggle task status

---

## Phase 8: CLI Menu and Application Flow

**Purpose**: Integrate all functions into a cohesive menu-driven application

### Menu Loop

- [X] T014 Create main menu display function in src/todo/cli.py
  - Print: "=== Todo Application ===" with 7 options
  - Reference: contracts/cli-commands.md "Main Menu" section
  - Preconditions: T008-T013 complete

- [X] T015 [P] Create input handling and routing function in src/todo/cli.py
  - Read user input (1-7)
  - Route to appropriate function
  - Handle invalid menu input
  - Reference: contracts/cli-commands.md "User Input" section
  - Preconditions: T014 complete, T008-T013 complete

- [X] T016 [P] Create run loop function in src/todo/cli.py
  - While True: display menu → get input → route to function
  - Option 7 (Exit): Print "Goodbye!" and return
  - Reference: contracts/cli-commands.md "CMD-007: Exit"
  - Preconditions: T015 complete

### Application Entry Point

- [X] T017 Create main.py at repository root
  - Import and call run() from todo.cli
  - Exit with code 0 on success
  - Reference: quickstart.md "Running the Application" section

**Checkpoint**: Application fully integrated

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: Validation utilities, cleanup, and final verification

### Input Validation Utilities

- [X] T018 [P] Create validate_task_id() function in src/todo/validation.py
  - Convert string to int
  - Validate positive number
  - Raise InvalidTaskInputError with appropriate message
  - Reference: data-model.md "Validation Integration" section

- [X] T019 [P] Create validate_description() function in src/todo/validation.py
  - Check non-empty after stripping
  - Check max length (10,000 chars)
  - Raise InvalidTaskInputError with appropriate message
  - Reference: data-model.md "Validation Integration" section

### Final Integration

- [X] T020 Update cli.py to use validation functions (T018, T019)
  - Replace inline validation with function calls
  - Preconditions: T008-T013, T018-T019 complete

### Verification

- [X] T021 Review contracts/cli-commands.md compliance
  - Verify all error messages match specification
  - Verify all success messages match specification
  - Verify all input flows match specification

**Checkpoint**: All features complete and verified

---

## Dependencies & Execution Order

### Phase Dependencies

| Phase | Depends On | Blocks |
|-------|------------|--------|
| Setup (1) | None | Foundational |
| Foundational (2) | Setup | All user stories |
| User Story 1 (3) | Foundational | Polish |
| User Story 2 (4) | Foundational | Polish |
| User Story 3 (5) | Foundational | Polish |
| User Story 4 (6) | Foundational | Polish |
| User Story 5 (7) | Foundational | Polish |
| CLI Menu (8) | All user stories | Polish |
| Polish (9) | All user stories | Complete |

### User Story Dependencies

All user stories depend ONLY on Foundational phase completion:
- **User Story 1 (Add)**: Can start after Phase 2 - No dependencies on other stories
- **User Story 2 (View)**: Can start after Phase 2 - No dependencies on other stories
- **User Story 3 (Update)**: Can start after Phase 2 - No dependencies on other stories
- **User Story 4 (Delete)**: Can start after Phase 2 - No dependencies on other stories
- **User Story 5 (Mark)**: Can start after Phase 2 - No dependencies on other stories

### Within Each User Story

- Models before services (T005 before T006)
- Storage before CLI functions (T006 before T008-T013)
- Core implementation before integration (T008-T013 before T014-T017)

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel (T001-T003)
- All Foundational tasks marked [P] can run in parallel (T004-T007)
- Once Foundational phase completes, all user stories can start in parallel
- Within User Story 5, T012 and T013 can run in parallel
- Within CLI Menu phase, T014, T015, T016 can run in parallel after T008-T013 complete
- Within Polish phase, T018 and T019 can run in parallel

---

## Parallel Execution Examples

### After Foundational Phase Complete

```bash
# All user stories can proceed in parallel:
Task: "T008 [US1] Implement add_task() in src/todo/cli.py"
Task: "T009 [US2] Implement display_tasks() in src/todo/cli.py"
Task: "T010 [US3] Implement update_task() in src/todo/cli.py"
Task: "T011 [US4] Implement delete_task() in src/todo/cli.py"
Task: "T012 [US5] Implement mark_complete() in src/todo/cli.py"
Task: "T013 [US5] Implement mark_incomplete() in src/todo/cli.py"
```

### Within CLI Menu Phase

```bash
# T014, T015, T016 depend on T008-T013:
Task: "T014 Create main menu display function in src/todo/cli.py"
Task: "T015 [P] Create input handling function in src/todo/cli.py"
Task: "T016 [P] Create run loop function in src/todo/cli.py"
```

### Within Polish Phase

```bash
# T018 and T019 are independent:
Task: "T018 [P] Create validate_task_id() in src/todo/validation.py"
Task: "T019 [P] Create validate_description() in src/todo/validation.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Add Task)
4. **STOP and VALIDATE**: Test add task functionality
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Demo (MVP!)
3. Add User Story 2 → Test independently → Demo
4. Add User Story 3 → Test independently → Demo
5. Add User Story 4 → Test independently → Demo
6. Add User Story 5 → Test independently → Demo
7. Add CLI Menu + Polish → Complete application
8. Each increment adds value without breaking previous features

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1 (Add) + CLI Menu integration
   - Developer B: User Story 2 (View)
   - Developer C: User Stories 3-5 (Update, Delete, Mark)
3. Stories complete and integrate independently

---

## Task Summary

| Phase | Task Count | Description |
|-------|------------|-------------|
| Phase 1: Setup | 3 | Project structure |
| Phase 2: Foundational | 4 | Models, storage, exceptions |
| Phase 3: US1 Add | 1 | Add task function |
| Phase 4: US2 View | 1 | View tasks function |
| Phase 5: US3 Update | 1 | Update task function |
| Phase 6: US4 Delete | 1 | Delete task function |
| Phase 7: US5 Mark | 2 | Mark complete/incomplete |
| Phase 8: CLI Menu | 4 | Menu loop, entry point |
| Phase 9: Polish | 4 | Validation, verification |
| **Total** | **21** | |

---

## References

- **Specification**: specs/001-inmemory-todo/spec.md
- **Plan**: specs/001-inmemory-todo/plan.md
- **Data Model**: specs/001-inmemory-todo/data-model.md
- **CLI Contracts**: specs/001-inmemory-todo/contracts/cli-commands.md
- **Quickstart**: specs/001-inmemory-todo/quickstart.md

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story is independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
