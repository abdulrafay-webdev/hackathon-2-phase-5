# Feature Specification: Local Distributed Todo System

**Feature Branch**: `6-local-distributed-todo`  
**Created**: 2026-02-08  
**Status**: Draft  
**Input**: User description: "(UPDATED)Create speckit.specify for Phase V (Local Only).Goal:Transform Todo Chatbot into a distributed event-driven system running locally on Minikube.User Features:- Recurring tasks- Due dates & reminders- Priorities- Tags- Search/filter/sortSystem Features:- Kafka events via Dapr Pub/Sub- Dapr state store- Dapr jobs for reminders- Service invocation via DaprUser Journeys:1. Task with due date → reminder scheduled via Dapr Jobs2. Recurring task completion → auto-create next task3. Task updates → audit log via Kafka4. Multi-client sync via eventsAcceptance Criteria:- All events flow through Kafka- Exact-time reminders via Dapr Jobs- Fully working on Minikube- No direct Kafka clients in app code- Deployable using Helm locally"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Task Creation with Reminders (Priority: P1)

Users can create tasks with specific due dates, ensuring they receive timely reminders.

**Why this priority**: Core functionality for a Todo app; enables time management.

**Independent Test**: Create a task with a due date 1 minute in the future and verify a reminder is triggered.

**Acceptance Scenarios**:

1. **Given** the user is on the task creation screen, **When** they create a task with a due date, **Then** the task is saved, an event is published, and a Dapr Job is scheduled for the reminder.
2. **Given** a scheduled reminder time arrives, **When** the Dapr Job triggers, **Then** a reminder notification is sent to the user (or logged if UI not connected).

---

### User Story 2 - Recurring Task Automation (Priority: P1)

Users can set tasks to recur, so they don't have to manually recreate them.

**Why this priority**: Essential for habit building and routine management.

**Independent Test**: Complete a recurring task and verify a new task instance appears.

**Acceptance Scenarios**:

1. **Given** a task with a recurrence rule (e.g., "daily"), **When** the user marks it as complete, **Then** the current task is updated to completed, and a new task instance is automatically created with the next due date.

---

### User Story 3 - Search and Organization (Priority: P1)

Users can organize tasks with tags and priorities and find them easily.

**Why this priority**: Usability requirement for managing large lists of tasks.

**Independent Test**: Filter tasks by a specific tag and verify only matching tasks are shown.

**Acceptance Scenarios**:

1. **Given** a list of mixed tasks, **When** the user filters by "High" priority, **Then** only high-priority tasks are displayed.
2. **Given** tasks with various tags, **When** the user searches for "Work", **Then** tasks tagged with "Work" are returned.

---

### User Story 4 - Multi-Client Sync (Priority: P2)

Users see updates immediately across different clients/tabs.

**Why this priority**: valid distributed system behavior; improves UX.

**Independent Test**: Open two browser tabs; update a task in one and observe the change in the other.

**Acceptance Scenarios**:

1. **Given** two active clients, **When** Client A marks a task as done, **Then** Client B receives the update event via Kafka/Dapr and updates its view without manual refresh.

---

### User Story 5 - Audit Logging (Priority: P2)

System administrators/Developers can track all changes for debugging and compliance.

**Why this priority**: Demonstrates the event-driven architecture's observability.

**Independent Test**: Perform various actions and verify the audit log contains entries for each.

**Acceptance Scenarios**:

1. **Given** the system is running, **When** any task is created, updated, or deleted, **Then** an immutable audit log entry is created via the audit service consuming the Kafka event.

### Edge Cases

- **Kafka Outage**: System should buffer events (via Dapr) or fail gracefully if the message bus is unreachable.
- **Duplicate Events**: Consumers must be idempotent; processing the same "Task Completed" event twice should not create two next-tasks.
- **Late Completion**: If a task is completed after the due date, the reminder (if not yet sent) should be cancelled, or if sent, ignored.
- **Dapr Sidecar Failure**: Service should retry connection or log error if sidecar is unavailable.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST allow creating tasks with title, description, due date, priority (Low, Medium, High), tags, and recurrence pattern (Daily, Weekly, Monthly).
- **FR-002**: System MUST schedule exact-time reminders using Dapr Jobs when a due date is present.
- **FR-003**: System MUST publish events to Kafka via Dapr Pub/Sub for all task lifecycle events (Created, Completed, Updated, Deleted).
- **FR-004**: System MUST automatically create the next instance of a recurring task upon completion of the current instance.
- **FR-005**: System MUST allow filtering and sorting of tasks by priority, due date, and tags.
- **FR-006**: System MUST persist all task data in a Postgres database via Dapr State Store or direct Dapr bindings (as per architecture).
- **FR-007**: System MUST use Dapr Service Invocation for synchronous inter-service communication where necessary.
- **FR-008**: System MUST maintain an audit log of all events via a dedicated consumer service.
- **FR-009**: System MUST be deployable to a local Minikube cluster using Helm.

### Key Entities

- **Task**: Represents a todo item. Attributes: ID, Title, Description, DueDate, Priority, Tags[], RecurrenceRule, IsComplete, CreatedAt.
- **Reminder**: A scheduled job for a task. Attributes: TaskID, TriggerTime, Status.
- **AuditEntry**: A record of a system event. Attributes: ID, EventType, EntityID, Payload, Timestamp.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of functional events (create, update, complete) are successfully published to Kafka and consumed by subscribers.
- **SC-002**: Reminders trigger within 5 seconds of the scheduled due time (validated via logs).
- **SC-003**: Recurring task regeneration occurs within 2 seconds of completion event processing.
- **SC-004**: Full system deployment to a fresh Minikube instance takes under 5 minutes using Helm.
- **SC-005**: Application code contains ZERO direct dependencies on Kafka client libraries (must use Dapr SDK).
