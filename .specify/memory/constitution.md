<!-- 
  Sync Impact Report:
  - Version change: 4.0.0 → 4.1.0 (Phase V Local Restriction)
  - Modified principles:
    - Renamed II: "Kubernetes-Native Deployment" → "Local-First Kubernetes" (Mandated Minikube, Prohibited Cloud)
    - Modified I: "Event-Driven Microservices" (Specified Local Kafka Cluster)
    - Modified VI: "Evolutionary Implementation" (Targeting Local Distributed Arch)
  - Templates status: 
    - ✅ plan-template.md (Compatible - generic structure)
    - ✅ tasks-template.md (Compatible - generic structure)
  - Follow-up TODOs: Ensure local Minikube environment has Dapr/Kafka pre-installed or installable via Helm.
-->

# Phase 5 – Todo Chatbot Constitution

## Core Principles

### I. Event-Driven Microservices
**Decoupled & Distributed.** The system creates value through the interaction of loosely coupled services.
- **Dapr Integration:** Use **Dapr** for all service-to-service invocation, state management, and pub/sub.
- **Kafka Backbone:** **Kafka** (running as a local cluster) is the central nervous system for asynchronous communication.
- **Decomposition:** Services must be independently deployable and scalable.

### II. Local-First Kubernetes
The platform is the computer (Minikube).
- **Minikube Mandate:** All workloads must be designed for and deployed to **Minikube**.
- **No Cloud Deployment:** **Strictly prohibit** any deployment to public cloud providers (AWS, GCP, Azure, Vercel, Railway).
- **Helm Standard:** All workloads must be packaged as **Helm Charts**, including Dapr annotations.
- **Infrastructure as Code:** No manual changes. All K8s resources are defined in specs and applied via Helm.

### III. Spec-Driven Development
Code follows Contract.
- **No Vibe Coding:** Every feature must start with a written Specification and Plan.
- **OpenAPI Mandatory:** All HTTP APIs must be defined via **OpenAPI** (auto-generated from code is acceptable but must be verified).
- **Design First:** Infrastructure and data models are defined in Markdown before implementation.

### IV. Async & Idempotent Design
Performance through non-blocking operations.
- **Async I/O:** All I/O operations (DB, Network) must be asynchronous (`async def`, `await`).
- **Idempotency:** Message consumers must handle duplicate events gracefully without data corruption.
- **Non-blocking:** User flows (like reminders) must not block the main interaction loop.

### V. Security & Compliance
Secure by default, even locally.
- **Secret Management:** Secrets are never hardcoded. Inject via **Kubernetes Secrets** accessed through **Dapr** secret stores.
- **Internal mTLS:** All service-to-service communication must be encrypted (enabled via Dapr by default).
- **Zero Trust:** Assume the network is hostile, even within Minikube.

### VI. Evolutionary Implementation
**Deploy the Existing.** We are moving the Phase 4 application to a Local Distributed Architecture.
- **Refactor for Local Cloud:** Refactor existing monoliths into microservices where architectural boundaries exist.
- **Maintain Compatibility:** Ensure feature parity with the previous phase during the migration.

## Development Workflow

1.  **Specify**: Define service boundaries and Dapr components in `specs/`.
2.  **Plan**: Architect the message flows and topics in `specs/<feature>/plan.md`.
3.  **Task**: Break down Dapr configuration and service implementation in `specs/<feature>/tasks.md`.
4.  **Implement**: Use AI Agents to generate Dapr-enabled Helm Charts and service code.
5.  **Verify**: Deploy to Minikube (with Kafka/Dapr) and validate end-to-end flows.

## Governance

**Amendments**: Changes to this constitution require a PR and approval from the project lead.
**Versioning**: Semantic Versioning. Major bumps for breaking governance changes.
**Compliance**: All infrastructure code and plans must reference these principles.

**Version**: 4.1.0 | **Ratified**: 2026-01-06 | **Last Amended**: 2026-02-08