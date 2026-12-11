# WorkMate

### A Permission-Aware AI Assistant for Employees

WorkMate is an AI-powered workplace assistant designed to help employees find information, access relevant company knowledge, and perform authorized workplace tasks through natural language.

The project uses **Halden Ridge Technologies**, a fictional company with 400 employees across Bengaluru and Austin, as its demonstration environment. All employee records and company data are synthetic.

## Project Goals

- Build an AI assistant that understands employee questions.
- Provide answers using relevant company information.
- Enforce role-based and row-level access permissions.
- Support secure workplace actions with authorization checks.
- Demonstrate practical AI engineering, backend development, and deployment skills.

## Planned Technology Stack

- **Language:** Python 3.12
- **Backend:** FastAPI, Pydantic v2, SQLAlchemy 2.x
- **Database:** PostgreSQL 16 with pgvector
- **AI Orchestration:** LangGraph
- **Tool Integration:** Model Context Protocol (MCP)
- **Knowledge Retrieval:** Retrieval-Augmented Generation (RAG)
- **Testing:** pytest, ruff
- **Infrastructure:** Docker, GitHub Actions
- **Analytics:** Power BI

## Security Principles

WorkMate is designed around a security-first architecture.

- Employee identity must come from a verified authentication token.
- Data access permissions are enforced through SQL filters and PostgreSQL row-level security.
- The AI model cannot generate arbitrary SQL queries against personal employee data.
- Every workplace action requires authorization and database-level verification.

## Development Status

**Current Phase:** Phase 0 — Environment Setup and Project Initialization

This project is being built incrementally, from local development through testing and deployment.

## Disclaimer

WorkMate is an independent portfolio project. Halden Ridge Technologies and all associated people, records, and business scenarios are fictional.