# Tasks: Todo In-Memory Python Console App

**Input**: Design documents from `/specs/001-todo-app-crud/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: No automated tests required - manual console-based validation only

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create src/ directory structure
- [ ] T002 Create specs history/ directory
- [ ] T003 Create README.md with project overview
- [ ] T004 [P] Create src/main.py with basic structure
- [ ] T005 [P] Create src/task.py with basic structure
- [ ] T006 [P] Create src/utils.py with basic structure

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T007 [P] Implement Task class in src/task.py with id, title, description, completed properties
- [ ] T008 [P] Implement TaskList class in src/task.py with tasks list and next_id
- [ ] T009 [P] Implement add_task method in TaskList class
- [ ] T010 [P] Implement get_task method in TaskList class
- [ ] T011 [P] Implement get_all_tasks method in TaskList class
- [ ] T012 [P] Implement update_task method in TaskList class
- [ ] T013 [P] Implement delete_task method in TaskList class
- [ ] T014 [P] Implement toggle_task_status method in TaskList class
- [ ] T015 [P] Implement input validation functions in src/utils.py
- [ ] T016 [P] Implement display formatting functions in src/utils.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Tasks (Priority: P1) 🎯 MVP

**Goal**: Implement ability to add new tasks to the todo list with required title and optional description

**Independent Test**: Can be fully tested by adding a task with a title and description, and verifying it appears in the task list.

### Implementation for User Story 1

- [ ] T017 [US1] Implement add_task functionality in main.py
- [ ] T018 [US1] Add menu option for adding tasks
- [ ] T019 [US1] Implement input validation for task title (1-200 chars, non-empty)
- [ ] T020 [US1] Implement input validation for task description (0-1000 chars)
- [ ] T021 [US1] Add error handling for invalid inputs when adding tasks
- [ ] T022 [US1] Test adding task with title and description
- [ ] T023 [US1] Test adding task with only title

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

**Goal**: Implement ability to view all tasks with their details in a tabular format

**Independent Test**: Can be fully tested by adding a few tasks and then viewing the complete list to verify all tasks are displayed correctly.

### Implementation for User Story 2

- [ ] T024 [US2] Implement view_tasks functionality in main.py
- [ ] T025 [US2] Add menu option for viewing tasks
- [ ] T026 [US2] Implement table formatting for displaying tasks
- [ ] T027 [US2] Handle empty task list case with appropriate message
- [ ] T028 [US2] Test viewing multiple tasks
- [ ] T029 [US2] Test viewing empty task list

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Tasks Complete (Priority: P1)

**Goal**: Implement ability to mark tasks as complete/incomplete by toggling their status

**Independent Test**: Can be fully tested by adding a task, marking it as complete, and verifying its status changes.

### Implementation for User Story 3

- [ ] T030 [US3] Implement mark_task_complete functionality in main.py
- [ ] T031 [US3] Add menu option for marking tasks complete
- [ ] T032 [US3] Implement ID validation for mark complete operation
- [ ] T033 [US3] Add error handling for invalid task IDs
- [ ] T034 [US3] Test marking incomplete task as complete
- [ ] T035 [US3] Test marking complete task as incomplete

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 4 - Update Task Details (Priority: P2)

**Goal**: Implement ability to update task details (title, description, status)

**Independent Test**: Can be fully tested by adding a task, updating its details, and verifying the changes are reflected.

### Implementation for User Story 4

- [ ] T036 [US4] Implement update_task functionality in main.py
- [ ] T037 [US4] Add menu option for updating tasks
- [ ] T038 [US4] Implement submenu for selecting what to update (title, description, status)
- [ ] T039 [US4] Implement validation for updated values
- [ ] T040 [US4] Add error handling for invalid task IDs
- [ ] T041 [US4] Test updating task title
- [ ] T042 [US4] Test updating task description
- [ ] T043 [US4] Test updating task status

---

## Phase 7: User Story 5 - Delete Tasks (Priority: P2)

**Goal**: Implement ability to delete tasks by ID

**Independent Test**: Can be fully tested by adding a task, deleting it, and verifying it no longer appears in the task list.

### Implementation for User Story 5

- [ ] T044 [US5] Implement delete_task functionality in main.py
- [ ] T045 [US5] Add menu option for deleting tasks
- [ ] T046 [US5] Implement ID validation for delete operation
- [ ] T047 [US5] Add confirmation prompt for deletion
- [ ] T048 [US5] Add error handling for invalid task IDs
- [ ] T049 [US5] Test deleting existing task
- [ ] T050 [US5] Test attempting to delete non-existent task

---

## Phase 8: CLI Interface Integration

**Goal**: Integrate all features into a cohesive menu-driven interface

- [ ] T051 Implement main menu loop with all options (1-5 + 0 for exit)
- [ ] T052 Add proper input validation for menu selection
- [ ] T053 Implement error handling for invalid menu choices
- [ ] T054 Add "Exit" functionality with goodbye message
- [ ] T055 Ensure all operations return to main menu after completion
- [ ] T056 Test complete menu flow with all operations

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T057 Implement comprehensive error handling for all edge cases
- [ ] T058 Add validation for non-numeric input where numeric is expected
- [ ] T059 Improve user messages and prompts for better UX
- [ ] T060 Add type hints throughout the codebase
- [ ] T061 Ensure code follows PEP 8 compliance
- [ ] T062 Update README.md with setup and usage instructions
- [ ] T063 Perform end-to-end testing of all features
- [ ] T064 Document any remaining edge cases or limitations

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable

### Within Each User Story

- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all implementation tasks for User Story 1 together:
Task: "Implement add_task functionality in main.py"
Task: "Add menu option for adding tasks"
Task: "Implement input validation for task title (1-200 chars, non-empty)"
Task: "Implement input validation for task description (0-1000 chars)"
Task: "Add error handling for invalid inputs when adding tasks"
Task: "Test adding task with title and description"
Task: "Test adding task with only title"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence