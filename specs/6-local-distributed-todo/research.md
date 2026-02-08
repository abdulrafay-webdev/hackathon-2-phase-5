# Research: Local Distributed Todo System

**Feature**: Local Distributed Todo System (Phase 5)
**Status**: Complete

## Technology Decisions

### 1. Kafka Provider: Strimzi (Local)
**Decision**: Use Strimzi Kafka Operator for Minikube.
**Rationale**: Explicitly suggested by user; provides K8s-native management of Kafka clusters.
**Alternatives**:
- Redpanda: Simpler but Strimzi is industry standard for K8s.
- Bitnami Helm Chart: Good, but Strimzi offering declarative `Kafka` resources fits "Spec-Driven" better.

### 2. Database: Local PostgreSQL (Bitnami)
**Decision**: Deploy PostgreSQL via Bitnami Helm Chart to Minikube.
**Rationale**: "NeonDB" is requested, but "Cloud Providers" are prohibited. Neon is PostgreSQL-compatible. Running standard Postgres locally satisfies the "Local Only" constraint while maintaining application compatibility.
**Alternatives**:
- Neon Local: Complex to set up in Minikube compared to standard Postgres.
- SQLite: Not suitable for distributed microservices (shared state issues).

### 3. Microservices Framework: Dapr
**Decision**: Use Dapr for all inter-service communication, state management, and pub/sub.
**Rationale**: Mandated by constitution/spec.
**Components**:
- `statestore`: Redis or Postgres (Postgres chosen to consolidate persistence).
- `pubsub`: Kafka (via Strimzi).
- `bindings`: Cron (for recurring checks if not using Dapr Jobs) or Dapr Jobs (explicitly requested).

### 4. Dapr Jobs for Reminders
**Decision**: Use Dapr Jobs API (alpha/beta feature) for precise scheduling.
**Rationale**: "Exact-time reminders via Dapr Jobs" is a functional requirement.

## Architecture Patterns

### Service Decomposition
1.  **Frontend (Next.js)**: Serves UI, acts as BFF. Communicates with Chat API via Dapr (or Ingress).
2.  **Chat API (FastAPI)**: "The Monolith" being broken down? Or just the entry point. Handles user commands.
3.  **Task Service (FastAPI)**: (New/Split) Manages Task CRUD and state.
4.  **Notification Service**: Subscribes to reminder triggers.
5.  **Recurring Service**: Subscribes to completion events.
6.  **Audit Service**: Subscribes to all events.

*Refinement*: To keep "Smallest Viable Change", we might keep `Chat API` as the main `Task Manager` for now, but offload *Async* tasks to other services.
*Decision*: 
- `todo-backend`: Main API (FastAPI) - handles CRUD, publishes events.
- `reminder-service`: Handles Dapr Job callbacks.
- `recurring-service`: Consumes `task.completed`.
- `audit-service`: Consumes `task.*`.

### Event Flow
- **Create**: Frontend -> Backend -> Save DB -> Publish `task.created` -> Audit Service.
- **Reminder**: Backend (schedules Job) -> Dapr -> (Time Passes) -> Dapr calls Reminder Service -> Notification.
- **Recur**: Frontend -> Backend (Complete) -> Publish `task.completed` -> Recurring Service -> (Logic) -> Call Backend (Create Next) -> Publish `task.created`.

## Unknowns Resolved
- **NeonDB Local?**: Resolved to standard Postgres.
- **Kafka Install**: Resolved to Strimzi.
