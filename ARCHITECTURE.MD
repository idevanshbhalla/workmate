# WorkMate — System Architecture

## ADR-001: Deterministic-First AI Architecture

**Status:** Accepted

### Problem

Using an LLM for every employee interaction increases inference costs, latency, and dependency on external AI providers.

### Decision

WorkMate follows a deterministic-first architecture.

- Predefined workflows handle routine employee operations.
- Frequently asked questions use direct knowledge lookup.
- Task operations use permission-aware backend APIs.
- RAG and LLMs handle questions requiring natural language understanding and reasoning.
- Authentication and authorization apply to every workflow.
- Core deterministic functionality remains available during LLM outages.

### Benefits

- Reduced inference costs.
- Lower response latency.
- Predictable execution.
- Improved reliability.
- Reduced dependence on external AI services.

### Trade-offs

- Additional routing logic must be maintained.
- Predefined workflows may not cover every employee request.
- Routing accuracy and actual cost savings must be evaluated.

### Architecture Diagram

![WorkMate Architecture](workmate_architecture.png)

## Capacity Estimation

WorkMate is designed for a fictional organization of 400 employees.

### Workload Assumptions

| Parameter | Value |
|---|---:|
| Employee count | 400 |
| Daily adoption | 60% |
| Requests per active employee | 10 |
| Deterministic request ratio | 70% |
| LLM-dependent request ratio | 30% |
| Input tokens per LLM request | 2,000 |
| Output tokens per LLM request | 500 |
| Working days per month | 22 |
| Working hours per day | 8 |

### Estimated System Load

| Metric | Estimated value |
|---|---:|
| Daily active users | 240 |
| Daily requests | 2,400 |
| Monthly requests | 52,800 |
| Monthly LLM requests | 15,840 |
| Average RPS | 0.0833 |
| Estimated peak RPS | 0.83 |
| Monthly LLM tokens | 39.6 million |

Peak RPS assumes a 10x multiplier over average traffic.

These values are planning assumptions and must be validated through usage monitoring and load testing.

### Infrastructure Implications

The estimated workload supports starting with a modular monolith and a single PostgreSQL instance. Distributed microservices and Kubernetes are not justified for the initial MVP.

LLM rate limits, permission enforcement, reliability and operational costs are higher priorities than horizontal scaling.

## LLM Cost Optimization

WorkMate follows a deterministic-first architecture.

| Metric | LLM-only | Deterministic-first |
|---|---:|---:|
| Daily LLM calls | 2,400 | 720 |
| Monthly LLM calls | 52,800 | 15,840 |
| Monthly tokens | 132M | 39.6M |

Estimated reduction in LLM calls and token consumption: 70%.

Actual savings depend on request distribution, prompt sizes, model usage and provider pricing.

## ADR-002 — Linux Development Environment

**Status:** Accepted

### Decision

Use Ubuntu through WSL2 for local backend development.

### Rationale

- Development-production parity with Linux servers.
- Compatibility with Linux-native tooling and dependencies.
- Docker integration.
- Consistency with Linux-based CI/CD environments.

### Trade-offs

- Additional WSL2 resource consumption.
- Dependency on Windows-to-WSL integration.
- Environment-specific networking and filesystem considerations.

## ADR-003 — Containerized Database Infrastructure

**Status:** Accepted

### Decision

Run PostgreSQL 16 with pgvector inside a Docker container managed by Docker Compose.

During initial development, FastAPI runs directly inside WSL2.

### Rationale

- Reproducible database infrastructure.
- Simplified dependency and version management.
- Persistent storage through named Docker volumes.
- Container isolation and health monitoring.
- Relational and vector search capabilities within one database.

### Trade-offs

- Additional container runtime overhead.
- A single database instance represents a single point of failure.
- Relational and vector workloads share database resources.
- Production deployment will require backup and recovery strategies.

## Local Infrastructure Architecture

```mermaid
flowchart TD
    A[Client] --> B[FastAPI]
    B --> C[SQLAlchemy]
    C --> D[Psycopg]
    D --> E[PostgreSQL 16 Container]
    E --> F[Relational Data]
    E --> G[pgvector Extension]
    E --> H[Persistent Docker Volume]
```

## Database Security Requirements

- Database port is bound to localhost during local development.
- Credentials are stored in environment variables.
- Administrator credentials are restricted to setup and migrations.
- Application runtime must use a restricted database role.
- Employee identity must originate from verified authentication tokens.
- Permissions must be enforced through SQL and PostgreSQL Row-Level Security.
- LLMs must never execute generated SQL against employee records.
- Every action must pass authorization checks and post-action verification.

Database role configuration and Row-Level Security implementation are pending.