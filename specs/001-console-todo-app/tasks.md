---
description: "Task list for In-Memory Python Console Todo App"
---

# Tasks: In-Memory Python Console Todo App

**Input**: Design documents from `specs/001-console-todo-app/`
**Prerequisites**: plan.md, spec.md, data-model.md

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure: `src/models`, `src/services`, `src/cli`, `tests/integration`, `tests/unit`
- [x] T002 Initialize `uv` project with `uv init`
- [x] T003 Create `requirements.txt`
- [x] T004 Configure `pytest` in `pyproject.toml`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T005 Create `Task` model in `src/models/task.py`
- [x] T006 Create `TaskRepository` service in `src/services/task_repository.py`

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Task (Priority: P1) 🎯 MVP

**Goal**: As a user, I want to add new tasks to my todo list so that I can keep track of what I need to do.
**Independent Test**: A user can run the application, add a task, and then view the task in the list.

### Implementation for User Story 1

- [x] T007 [US1] Implement "add task" command in `src/cli/main.py`
- [x] T008 [US1] Add unit test for "add task" in `tests/unit/test_cli.py`

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Tasks (Priority: P1)

**Goal**: As a user, I want to view all my current tasks so that I can see what I need to work on.
**Independent Test**: A user can add multiple tasks and then view the entire list.

### Implementation for User Story 2

- [x] T009 [US2] Implement "view tasks" command in `src/cli/main.py`
- [x] T010 [US2] Add unit test for "view tasks" in `tests/unit/test_cli.py`

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Task Complete (Priority: P2)

**Goal**: As a user, I want to mark a task as complete so that I can track my progress.
**Independent Test**: A user can add a task, mark it complete, and then view the list to see its updated status.

### Implementation for User Story 3

- [x] T011 [US3] Implement "mark task complete" command in `src/cli/main.py`
- [x] T012 [US3] Add unit test for "mark task complete" in `tests/unit/test_cli.py`

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 4 - Update Task (Priority: P2)

**Goal**: As a user, I want to update the description of an existing task so that I can correct errors or refine details.
**Independent Test**: A user can add a task, update its description, and then view the list to see the changed description.

### Implementation for User Story 4

- [x] T013 [US4] Implement "update task" command in `src/cli/main.py`
- [x] T014 [US4] Add unit test for "update task" in `tests/unit/test_cli.py`

---

## Phase 7: User Story 5 - Delete Task (Priority: P3)

**Goal**: As a user, I want to delete a task so that I can remove unwanted or completed items from my list.
**Independent Test**: A user can add a task, delete it, and then view the list to confirm its removal.

### Implementation for User Story 5

- [x] T015 [US5] Implement "delete task" command in `src/cli/main.py`
- [x] T016 [US5] Add unit test for "delete task" in `tests/unit/test_cli.py`

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T017 Refine error handling and user feedback in `src/cli/main.py`
- [ ] T018 Add integration tests in `tests/integration/test_app.py`
- [ ] T019 Update `quickstart.md` with final instructions

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-7)**: All depend on Foundational phase completion
- **Polish (Phase N)**: Depends on all user stories being complete

### User Story Dependencies

- All user stories can be implemented independently after the Foundational phase is complete.

### Within Each User Story

- Implementation before tests.

### Parallel Opportunities

- All Setup tasks can run in parallel.
- All Foundational tasks can run in parallel.
- All user stories can be worked on in parallel by different team members.
- Tests for each user story can be written in parallel with the implementation.
