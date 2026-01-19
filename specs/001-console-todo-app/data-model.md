# Data Model for In-Memory Python Console Todo App (Phase I)

**Date**: 2026-01-16
**Input**: `spec.md`

## Task Entity

Represents a single todo item in the application.

### Fields

| Field         | Type    | Description                   | Validation Rules |
|---------------|---------|-------------------------------|------------------|
| `id`          | integer | Unique identifier for the task| Must be a unique, positive integer. |
| `description` | string  | The content of the task.      | Must not be empty. |
| `is_complete` | boolean | The completion status of the task. | Defaults to `false`. |

### Relationships

- The `Task` entity has no relationships with other entities in this phase.

### State Transitions

- A `Task` is created with `is_complete` set to `false`.
- The `is_complete` field can be changed to `true` to mark the task as complete. This is a one-way transition for this phase.
- The `description` can be updated at any time.
