# Data Model: Local Distributed Todo System

## Entity Relationship Diagram (Conceptual)

```mermaid
erDiagram
    TASK {
        uuid id PK
        string title
        string description
        timestamp due_date
        string priority "Low, Medium, High"
        string[] tags
        string recurrence_rule "Daily, Weekly, Monthly"
        boolean is_complete
        timestamp created_at
        timestamp updated_at
    }
    
    AUDIT_ENTRY {
        uuid id PK
        string event_type
        uuid entity_id
        json payload
        timestamp timestamp
    }
    
    REMINDER_JOB {
        string job_id PK "Dapr Job ID"
        uuid task_id
        timestamp trigger_time
    }
```

## Schema Definitions (SQL / Dapr State)

### Tasks Table (PostgreSQL)

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| `id` | UUID | PRIMARY KEY | Unique Task ID |
| `title` | TEXT | NOT NULL | Task summary |
| `description` | TEXT | | Details |
| `due_date` | TIMESTAMPTZ | | When it's due |
| `priority` | VARCHAR(10) | DEFAULT 'Medium' | Low, Medium, High |
| `tags` | TEXT[] | | Array of tags |
| `recurrence_rule` | VARCHAR(20) | | Daily, Weekly, etc. |
| `is_complete` | BOOLEAN | DEFAULT FALSE | Completion status |
| `created_at` | TIMESTAMPTZ | DEFAULT NOW() | |
| `updated_at` | TIMESTAMPTZ | DEFAULT NOW() | |

### Audit Log (PostgreSQL)

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| `id` | UUID | PRIMARY KEY | |
| `event_type` | VARCHAR(50) | NOT NULL | created, completed, etc. |
| `entity_id` | UUID | NOT NULL | Reference to Task ID |
| `payload` | JSONB | | Snapshot of data at event time |
| `timestamp` | TIMESTAMPTZ | DEFAULT NOW() | |

## Dapr Components

### Pub/Sub (Kafka)
- **Component Name**: `todo-pubsub`
- **Topics**: 
  - `todo.events` (partitioned by Entity ID for ordering)

### State Store (PostgreSQL)
- **Component Name**: `todo-statestore`
- **Strategy**: Actor state or CRUD? Using CRUD via Dapr state API or direct DB connection?
- **Decision**: Constitution says "DB: Neon Postgres". Spec says "Persist... via Dapr State Store OR direct Dapr bindings".
- **Refinement**: For complex queries (Sort/Filter), **Direct DB Access** (using SQLAlchemy/SQLModel) is superior to Dapr State Store (Key/Value).
- **Hybrid Approach**: 
  - Use **Direct Postgres Connection** for Core Task CRUD (Rich Query support).
  - Use **Dapr State Store** for Dapr Actors (if used) or simple KV needs.
  - *Correction*: Spec FR-006 allows "direct Dapr bindings". We will use standard SQLModel connection for the `todo-backend` to allow rich filtering/sorting, as Dapr State Store query API is limited.

### Jobs (Dapr)
- **Component Name**: `todo-jobs`
- **Type**: `jobs` (Dapr Scheduler)
