# CLI Contracts: Phase I - In-Memory Todo Console Application

**Phase**: 1 - Design
**Date**: 2025-12-28
**Feature**: 001-inmemory-todo

## Overview

This document defines the CLI interface contracts for the todo application. It specifies user interactions, input formats, output formats, and error handling for each menu option.

## Main Menu

### Display Format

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

### User Input

- Single digit (1-7) followed by Enter
- Invalid input: "Please enter a number between 1 and 7"

## Command Contracts

### CMD-001: Add Task

**Menu Option**: 1

**Input Flow**:
```
Enter task description: <user输入>
```

**Validation**:
- Description must be non-empty (after stripping whitespace)
- Maximum length: 10,000 characters

**Success Output**:
```
Task added successfully (ID: X)
```

**Error Output**:
```
Error: Task description cannot be empty
```

**Returns to**: Main menu

---

### CMD-002: View Tasks

**Menu Option**: 2

**Input Flow**: No additional input required

**Empty State Output**:
```
=== Todo Application ===

No tasks yet. Add a task to get started!

Total: 0 tasks
```

**Non-Empty State Output**:
```
=== Todo Application ===

1. [ ] Buy groceries
2. [x] Call mom (completed)
3. [ ] Finish report

Total: 3 tasks
```

**Format Rules**:
- Tasks displayed in ID order (ascending)
- Incomplete tasks: `[ ] <description>`
- Complete tasks: `[x] <description> (completed)`
- Blank line before task list
- "Total: N tasks" after list

**Returns to**: Main menu

---

### CMD-003: Update Task

**Menu Option**: 3

**Input Flow**:
```
Enter task ID: <用户输入>
Enter new description: <用户输入>
```

**Validation**:
- Task ID must be a positive integer
- Task ID must exist in storage
- Description must be non-empty

**Success Output**:
```
Task updated successfully
```

**Error Outputs**:
```
Error: Please enter a valid number
```
```
Error: Task with ID X not found
```
```
Error: Task description cannot be empty
```

**Returns to**: Main menu

---

### CMD-004: Delete Task

**Menu Option**: 4

**Input Flow**:
```
Enter task ID: <用户输入>
```

**Validation**:
- Task ID must be a positive integer
- Task ID must exist in storage

**Success Output**:
```
Task deleted successfully
```

**Error Outputs**:
```
Error: Please enter a valid number
```
```
Error: Task with ID X not found
```

**Returns to**: Main menu

---

### CMD-005: Mark Task Complete

**Menu Option**: 5

**Input Flow**:
```
Enter task ID: <用户输入>
```

**Validation**:
- Task ID must be a positive integer
- Task ID must exist in storage

**Success Output**:
```
Task marked as complete
```

**Error Outputs**:
```
Error: Please enter a valid number
```
```
Error: Task with ID X not found
```

**Returns to**: Main menu

---

### CMD-006: Mark Task Incomplete

**Menu Option**: 6

**Input Flow**:
```
Enter task ID: <用户输入>
```

**Validation**:
- Task ID must be a positive integer
- Task ID must exist in storage

**Success Output**:
```
Task marked as incomplete
```

**Error Outputs**:
```
Error: Please enter a valid number
```
```
Error: Task with ID X not found
```

**Returns to**: Main menu

---

### CMD-007: Exit

**Menu Option**: 7

**Input Flow**: No additional input required

**Output**:
```
Goodbye!
```

**Action**: Application terminates

## Error Message Reference

| Error Type | Message Template | Example |
|------------|------------------|---------|
| Invalid number | "Error: Please enter a valid number" | User types "abc" |
| Task not found | "Error: Task with ID X not found" | User references non-existent ID |
| Empty description | "Error: Task description cannot be empty" | User presses Enter without typing |

## Input Handling Specifications

### Valid ID Format

- Positive integer: 1, 2, 3, ...
- No leading zeros (except "0" itself which is invalid)
- No decimal points
- No negative numbers
- No whitespace (handled by input() stripping)

### Valid Description Format

- Non-empty after stripping leading/trailing whitespace
- Maximum 10,000 characters
- Any characters allowed (including spaces, punctuation)

### Input Example Session

```
=== Todo Application ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Mark Task Incomplete
7. Exit

> 1
Enter task description: Buy groceries
Task added successfully (ID: 1)

> 1
Enter task description: Call mom
Task added successfully (ID: 2)

> 1
Enter task description: Finish report
Task added successfully (ID: 3)

> 2

=== Todo Application ===

1. [ ] Buy groceries
2. [ ] Call mom
3. [ ] Finish report

Total: 3 tasks

> 5
Enter task ID: 2
Task marked as complete

> 2

=== Todo Application ===

1. [ ] Buy groceries
2. [x] Call mom (completed)
3. [ ] Finish report

Total: 3 tasks

> 7
Goodbye!
```

## Exit Codes

| Code | Meaning |
|------|---------|
| 0 | Successful execution |
| 1 | Unexpected error (should not occur in normal use) |
