---
description: "Task list for Local Distributed Todo System (Phase 5)"
---

# Tasks: Local Distributed Todo System

**Input**: Design documents from `/specs/6-local-distributed-todo/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: OPTIONAL (User Scenarios provide acceptance criteria).

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Backend**: `backend/src/`
- **Frontend**: `frontend/src/`
- **K8s**: `k8s/`
- **Helm**: `k8s/helm/`

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Initialize Phase 5 directory structure and copy existing backend/frontend code to `backend/` and `frontend/`
- [x] T002 Create `k8s/kafka-cluster.yaml` for Strimzi Kafka definition
- [x] T003 Create `k8s/helm/todo-app/Chart.yaml` and `values.yaml` scaffolding
- [x] T004 [P] Create Dockerfiles for `backend/Dockerfile` and `frontend/Dockerfile` targeting Minikube
- [x] T005 [P] Create `quickstart.md` validation script (or verify manual steps work)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T006 Install Dapr, Strimzi, and Postgres on Minikube (using instructions from `quickstart.md`)
- [x] T007 Configure Dapr Component `pubsub` (Kafka) in `k8s/helm/todo-app/templates/dapr-pubsub.yaml`
- [x] T008 Configure Dapr Component `statestore` (Postgres) in `k8s/helm/todo-app/templates/dapr-statestore.yaml`
- [x] T009 [P] Update `backend/requirements.txt` with `dapr-python-sdk` and `fastapi`
- [x] T010 Implement Dapr client wrapper/utility in `backend/src/core/dapr_client.py` for consistent access
- [x] T011 Create database migration scripts for Task/Reminder/Audit tables in `backend/alembic/versions/`

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Task Creation with Reminders (Priority: P1) 🎯 MVP

**Goal**: Users can create tasks with specific due dates, ensuring they receive timely reminders.

**Independent Test**: Create a task with a due date 1 minute in the future and verify a reminder is triggered.

### Implementation for User Story 1

- [x] T012 [P] [US1] Create Task model in `backend/src/todo_service/models.py`
- [x] T013 [P] [US1] Create Reminder Dapr Job handler in `backend/src/reminder_service/main.py`
- [x] T014 [US1] Implement Create Task endpoint in `backend/src/todo_service/api.py` (saves to DB, publishes `task.created`, schedules Dapr Job)
- [x] T015 [US1] Configure Dapr Component `jobs` in `k8s/helm/todo-app/templates/dapr-jobs.yaml`
- [x] T016 [US1] Update `frontend/src/components/CreateTask.tsx` to call new backend endpoint
- [x] T017 [US1] Add `Task Created` event publisher logic in `backend/src/todo_service/events.py`

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Recurring Task Automation (Priority: P1)

**Goal**: Users can set tasks to recur, so they don't have to manually recreate them.

**Independent Test**: Complete a recurring task and verify a new task instance appears.

### Implementation for User Story 2

- [ ] T018 [P] [US2] Create Recurring Task Service in `backend/src/recurring_service/main.py` (subscribes to `task.completed`)
- [ ] T019 [US2] Implement logic to calculate next due date in `backend/src/recurring_service/logic.py`
- [ ] T020 [US2] Implement `task.completed` event consumer in `backend/src/recurring_service/consumer.py`
- [ ] T021 [US2] Update `backend/src/todo_service/api.py` to publish `task.completed` on task completion
- [ ] T022 [US2] Implement Dapr Service Invocation call to `todo-backend` to create next task in `backend/src/recurring_service/main.py`

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Search and Organization (Priority: P1)

**Goal**: Users can organize tasks with tags and priorities and find them easily.

**Independent Test**: Filter tasks by a specific tag and verify only matching tasks are shown.

### Implementation for User Story 3

- [ ] T023 [P] [US3] Update Task model with Tags/Priority in `backend/src/todo_service/models.py` (if not fully covered in US1)
- [ ] T024 [US3] Implement Search/Filter endpoints in `backend/src/todo_service/api.py` (using SQLModel filtering)
- [ ] T025 [US3] Create Search/Filter UI components in `frontend/src/components/TaskFilter.tsx`
- [ ] T026 [US3] Integrate filter logic into Task List view in `frontend/src/components/TaskList.tsx`

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 4 - Multi-Client Sync (Priority: P2)

**Goal**: Users see updates immediately across different clients/tabs.

**Independent Test**: Open two browser tabs; update a task in one and observe the change in the other.

### Implementation for User Story 4

- [ ] T027 [P] [US4] Create WebSocket/SSE endpoint in `backend/src/todo_service/realtime.py` (or use Dapr pubsub to frontend if supported via proxy)
- [ ] T028 [US4] Implement frontend subscription to real-time events in `frontend/src/hooks/useRealtime.ts`
- [ ] T029 [US4] Update `backend/src/todo_service/events.py` to push updates to connected clients

**Checkpoint**: Real-time sync enabled.

---

## Phase 7: User Story 5 - Audit Logging (Priority: P2)

**Goal**: System administrators/Developers can track all changes for debugging and compliance.

**Independent Test**: Perform various actions and verify the audit log contains entries for each.

### Implementation for User Story 5

- [ ] T030 [P] [US5] Create Audit Service in `backend/src/audit_service/main.py`
- [ ] T031 [US5] Implement generic event consumer for `task.*` topics in `backend/src/audit_service/consumer.py`
- [ ] T032 [US5] Implement Audit Log persistence (to DB) in `backend/src/audit_service/repo.py`
- [ ] T033 [US5] Create simple API to view audit logs in `backend/src/audit_service/api.py` (optional for verification)

**Checkpoint**: Full observability.

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T034 [P] Verify Helm Chart deployment for all services (`k8s/helm/todo-app/`)
- [ ] T035 Verify Strimzi Kafka resilience (restart broker, verify message delivery)
- [ ] T036 Verify Dapr Sidecar injection and mTLS status
- [ ] T037 Run full regression test of all User Stories on Minikube

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies.
- **Foundational (Phase 2)**: Depends on Phase 1. BLOCKS all user stories.
- **User Stories (Phase 3-7)**: All depend on Foundational phase.
  - US1 (Reminders) is base MVP.
  - US2 (Recurring) depends on US1 (Task Creation).
  - US3 (Search) extends US1.
  - US4 (Sync) depends on Event Bus (US1).
  - US5 (Audit) depends on Event Bus (US1).

### Parallel Opportunities

- Models, Dapr Configuration, and Frontend Components can often be built in parallel.
- US3, US4, US5 can essentially run in parallel once US1 is stable.

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Setup + Foundational.
2. Implement **Create Task** + **Dapr Job Reminder**.
3. Verify on Minikube. This proves the "Local Distributed" architecture works.

### Incremental Delivery

1. Add **Recurring Tasks** (US2) - Proves Event-Driven flow (`task.completed` -> `new task`).
2. Add **Search/Filter** (US3) - Proves Data Access patterns.
3. Add **Real-time** & **Audit** (US4/5) - Proves advanced Dapr/Kafka capabilities.