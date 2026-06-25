# Baluarte — Colombian Legal Tech Platform

## Project Description

Baluarte automates the generation of executive debt collection lawsuits (*demandas ejecutivas de cobro de pagaré*) under Colombian law (articles 422 and 430 of the Código General del Proceso — CGP). Users upload a promissory note (*pagaré*), the system extracts key data using AI, and generates a ready-to-file lawsuit document (.docx).

## Architecture

- **Backend:** FastAPI (Python 3.11) — REST API, document generation, AI integration
- **Frontend:** Next.js 14 (TypeScript, Tailwind CSS, App Router) — user interface
- **Database:** PostgreSQL — case and user data persistence
- **Cache/Queue:** Redis — session management, background tasks
- **AI:** Anthropic Claude API — document data extraction and legal text generation
- **Storage:** S3-compatible — uploaded documents and generated files

## Current Phase

**Phase 1 — MVP:** Single-creditor pagaré lawsuit generation with manual review before filing.

## Directory Structure

```
baluarte/
  backend/          # FastAPI application
    app/
      api/routes/   # API endpoint modules
      models/       # SQLAlchemy ORM models
      schemas/      # Pydantic request/response schemas
      services/     # Business logic and external integrations
      templates/    # .docx lawsuit templates
    alembic/        # Database migrations
  frontend/         # Next.js application
    app/            # App Router pages and layouts
    components/     # React components
    lib/            # Utilities and API client
```

## Development Conventions

- **Language:** Backend code and comments in English. Legal templates and user-facing text in Spanish.
- **Python style:** Ruff for linting and formatting. Type hints on all function signatures.
- **TypeScript style:** ESLint + Prettier via Next.js defaults. Strict mode enabled.
- **API design:** RESTful, versioned under `/api/v1/`. Pydantic models for all request/response bodies.
- **Database:** Alembic for migrations. Never modify the database schema manually.
- **Commits:** Conventional commits (`feat:`, `fix:`, `docs:`, `chore:`).

## Key Commands

```bash
# Start all services
docker compose up

# Backend only (local dev)
cd backend && uvicorn app.main:app --reload --port 8000

# Frontend only (local dev)
cd frontend && pnpm dev

# Run backend tests
cd backend && pytest

# Lint backend
cd backend && ruff check . && ruff format --check .

# Lint frontend
cd frontend && pnpm lint

# Database migrations
cd backend && alembic upgrade head
cd backend && alembic revision --autogenerate -m "description"
```

## Security Principles

- **Human-in-the-loop:** All AI-generated legal documents require explicit user review and approval before any action is taken.
- **Data protection:** Compliance with Colombian data protection law (Ley 1581 de 2012). Personal data encrypted at rest and in transit.
- **Secrets management:** No secrets in code. All credentials via environment variables.
- **Input validation:** Strict validation on all user inputs. Sanitize file uploads.
- **Authentication:** JWT-based auth (planned for Phase 1 completion).
