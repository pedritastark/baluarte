# Baluarte

Colombian legal tech platform for automating executive debt collection lawsuits.

## Quick Start

```bash
# Copy environment variables
cp .env.example .env

# Start all services
docker compose up

# Backend: http://localhost:8000
# Frontend: http://localhost:3000
# Health check: http://localhost:8000/health
```

## Local Development

```bash
# Backend
cd backend
pip install -e ".[dev]"
uvicorn app.main:app --reload --port 8000

# Frontend
cd frontend
pnpm install
pnpm dev
```
