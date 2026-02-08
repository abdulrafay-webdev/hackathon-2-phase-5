# Implementation Plan: Local Distributed Todo System

**Branch**: `6-local-distributed-todo` | **Date**: 2026-02-08 | **Spec**: [specs/6-local-distributed-todo/spec.md](spec.md)
**Input**: Feature specification from `specs/6-local-distributed-todo/spec.md`

## Summary

Transform the existing Todo Chatbot into a distributed, event-driven microservices architecture running locally on Minikube. The system will utilize Dapr for service invocation, pub/sub (Kafka), state management (Postgres), and jobs (reminders). Deployment will be fully automated via Helm.

## Technical Context

**Language/Version**: Python 3.11 (Backend), TypeScript 5.x (Frontend)
**Primary Dependencies**: 
- **Backend**: FastAPI, SQLModel, Dapr SDK (python-sdk)
- **Frontend**: Next.js 14, Dapr JS SDK (optional, or via API Proxy)
- **Infrastructure**: Minikube (K8s), Helm, Strimzi (Kafka), Bitnami PostgreSQL
**Storage**: PostgreSQL 15+ (via Bitnami Helm Chart)
**Testing**: Pytest (Backend), Jest/Playwright (Frontend), K6 (Performance)
**Target Platform**: Minikube (Local Kubernetes Cluster)
**Project Type**: Distributed Microservices
**Performance Goals**: Reminders < 5s latency, Event processing < 2s
**Constraints**: strictly local (no cloud), declarative specs (Helm/K8s manifests), async-first

## Constitution Check

*GATE: Passed.*
- **Principle I (Microservices/Dapr)**: Architecture uses Dapr for all comms.
- **Principle II (Local-First K8s)**: Targeting Minikube exclusively.
- **Principle IV (Async)**: Kafka used for event bus.
- **Principle VI (Evolutionary)**: Refactoring existing backend/frontend codebases.

## Project Structure

### Documentation (this feature)

```text
specs/6-local-distributed-todo/
├── plan.md              # This file
├── research.md          # Technical decisions (Kafka/DB/Dapr)
├── data-model.md        # ERD and Schema definitions
├── quickstart.md        # Minikube setup guide
├── contracts/           # OpenAPI specs
│   └── openapi.yaml
└── tasks.md             # Implementation tasks
```

### Source Code (repository root)

```text
backend/
├── src/
│   ├── todo_service/    # Main CRUD service (FastAPI)
│   ├── reminder_service/# Dapr Jobs handler
│   ├── audit_service/   # Kafka Consumer
│   └── recurring_service/# Task completion handler
├── tests/
└── helm/                # Service-specific charts (if split)

frontend/
├── src/                 # Next.js App
└── helm/

k8s/
├── helm/                # Main Umbrella Chart
│   ├── todo-app/
│   │   ├── templates/
│   │   └── values.yaml
│   └── infrastructure/  # Dependencies (or use Helm dependencies)
└── kafka/               # Strimzi CRDs
```

**Structure Decision**: Monorepo approach with separate Docker builds for each service. `backend/` will contain code for all Python microservices (shared lib possible), or split into `backend/services/<name>`.
*Decision*: Split `backend` into modular monolith for Phase 5 to avoid repo restructuring overhead, but deploy as separate pods with different entrypoints if needed, or keep as single service if boundaries allow.
*Refinement*: To strictly follow "Distributed" goal, we will deploy:
1. `todo-backend` (FastAPI)
2. `audit-worker` (Python Consumer)
3. `reminder-worker` (Python Dapr Job Handler)
All can live in `backend/` but run with different commands.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| Multiple Services | "Distributed" requirement | Monolith doesn't demonstrate Dapr/Kafka capabilities requested. |
| Kafka on Minikube | "Event-driven" requirement | In-memory Pub/Sub insufficient for persistence/durability requirements. |
| Dapr | "Dapr" requirement | Standard REST/gRPC coupling violates "Loose coupling via Dapr" principle. |
