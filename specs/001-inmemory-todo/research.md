# Research: Phase I - In-Memory Todo Console Application

**Phase**: 0 - Research
**Date**: 2025-12-28
**Feature**: 001-inmemory-todo

## Overview

Research findings for the Phase I in-memory todo console application. This document captures technical decisions and rationales for implementing the todo application using Python standard library.

## Technical Decisions

### Task ID Generation Strategy

**Decision**: Sequential integer IDs starting from 1

**Rationale**:
- Simple and predictable for users
- Easy to implement using a counter variable
- Matches user expectation of "task numbers"
- No collision handling needed for in-memory storage

**Alternatives Considered**:
- UUIDs: Overkill for single-user console app, harder for users to type
- Timestamp-based: Risk of collisions if tasks created in same second
- Random IDs: Risk of collisions, harder to validate

### In-Memory Storage Structure

**Decision**: Python dictionary keyed by task ID

**Rationale**:
- O(1) lookup time for all operations
- Simple to implement and test
- Natural fit for the spec's ID-based operations
- Minimal memory overhead

**Alternatives Considered**:
- List: O(n) lookup for ID-based operations
- Set: Doesn't support storing task metadata

### Data Class Implementation

**Decision**: Use Python `dataclasses.dataclass` for Task entity

**Rationale**:
- Built into Python 3.7+ (constitution requires 3.11+)
- Clean, readable code with automatic `__init__`, `__repr__`, etc.
- Type hints integrate naturally
- Easy to test and modify

**Alternatives Considered**:
- Named tuple: Immutable, harder to update
- Pydantic: External dependency not allowed
- Custom class: More boilerplate, dataclass is standard

### CLI Input Handling

**Decision**: Use Python `input()` function with try-except for validation

**Rationale**:
- Standard library only (no dependencies)
- Cross-platform compatible
- Simple to test with mock stdin
- Matches user expectation for console apps

**Alternatives Considered**:
- `argparse`: Better for command-line arguments, not interactive menus
- `click`: External dependency
- `typer`: External dependency

### Error Handling Strategy

**Decision**: Custom exception classes with user-friendly messages

**Rationale**:
- Clear separation between errors and valid results
- Enables testing of error paths
- User messages match spec requirements
- Follows constitution principle of "no silent failures"

**Exception Types**:
- `TaskNotFoundError`: Raised when task ID doesn't exist
- `InvalidInputError`: Raised for non-numeric or empty input

## Python Standard Library Usage

| Feature | Module | Purpose |
|---------|--------|---------|
| Data class | `dataclasses` | Task entity definition |
| Date/time | `datetime` | Task creation timestamp |
| Input/output | Built-in `input()`, `print()` | User interaction |
| Type hints | `typing` | Static type checking support |

## Code Organization

### Separation of Concerns

1. **models.py**: Task dataclass definition
2. **storage.py**: In-memory storage with ID counter
3. **cli.py**: Menu loop and user interaction
4. **main.py**: Application entry point

**Rationale**: This separation enables:
- Unit testing of each layer in isolation
- Future refactoring without complete rewrite
- Clear ownership of responsibilities

### Module Dependencies

```
main.py → cli.py → storage.py → models.py
```

No circular dependencies. Each module has a single responsibility.

## Testing Strategy

### Unit Tests (pytest)

- **test_models.py**: Task dataclass behavior
- **test_storage.py**: CRUD operations, ID generation, error cases
- **test_cli.py**: Menu flow, input validation, output format

### Test Coverage Goals

- All public functions tested
- Edge cases covered (empty input, invalid IDs, etc.)
- Error paths verified with appropriate exceptions

## Performance Considerations

### Memory Usage

- Each Task: ~80 bytes overhead + description string
- 10,000 tasks: ~1-2 MB (acceptable for console app)
- No memory leaks (all data released on exit)

### Response Time

- All operations: O(1) for dictionary operations
- Display: O(n) where n = number of tasks
- Target: < 100ms for all user-facing operations

## Security Considerations

- No user input is executed as code
- No file or network access
- Single-user session with no data sharing
- No secrets or credentials stored

## Conclusion

The Phase I implementation can be completed using only Python standard library. The design prioritizes simplicity, testability, and adherence to the specification while maintaining clean architecture principles.

**Recommendation**: Proceed to Phase 1 design with this architecture.
