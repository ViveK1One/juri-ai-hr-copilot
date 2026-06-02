# Juri AI - Human First HR Copilot

Production-oriented monorepo for an AI-powered HR copilot with human-in-the-loop controls.

## Architecture Diagram

```mermaid
flowchart LR
    U[HR User] --> FE[React Frontend]
    U --> S[Slack Bot]
    U --> T[Teams Bot]
    FE --> API[FastAPI Backend]
    S --> API
    T --> API
    API --> MM[Multi-Model Router\nOpenAI/Anthropic/Gemini]
    API --> PG[(PostgreSQL)]
    API --> CH[(ChromaDB)]
    API --> PR[Prometheus]
    PR --> GR[Grafana]
    API --> N8N[n8n Workflows]
```

## Core Capabilities
- HR Knowledge Assistant (RAG-ready endpoint and policy assistant flow)
- Personality Engine with "Juri" system prompt
- Workflow Analyzer and Playbook Generator
- Slack + Teams sample bot integrations
- JWT auth, RBAC checks, audit logging
- Prometheus metrics + Grafana dashboards
- Docker Compose deployment and GitHub Actions CI

## Project Structure
- `backend/` FastAPI, LangChain, multi-model orchestration, security
- `frontend/` React + TypeScript management UI
- `bots/` Slack and Teams sample bots
- `monitoring/` Prometheus + Grafana provisioning
- `datasets/` example HR data
- `n8n/` automation workflow example
- `docs/` API docs and architecture guidance

## Quick Start
1. Set API keys as env vars (`OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `GEMINI_API_KEY`).
2. Run:
   - `docker compose up --build`
3. Open:
   - Frontend: http://localhost:5173
   - Backend docs: http://localhost:8000/docs
   - Grafana: http://localhost:3000

## Backend Endpoints
- `POST /api/v1/auth/login`
- `POST /api/v1/assistant/ask`
- `POST /api/v1/workflows/analyze`
- `POST /api/v1/playbook/generate`
- `GET /health`
- `GET /metrics`

## Voice AI Notes
Voice mode is scaffolded in architecture. Add provider connectors (Whisper, Deepgram, ElevenLabs, or Azure Speech) in `backend/src/application/services` and expose streaming websocket endpoints.

## Security and Governance
- JWT authentication
- Role-based access dependency guards
- Request-level audit logging
- Human escalation framing embedded in system prompt

## License

MIT License — see [LICENSE](LICENSE).

## Environment variables

Copy `.env.example` to `.env` locally. The `.env` file is gitignored and must never be pushed to GitHub.

## Next Production Hardening
- Add Alembic migrations and concrete repository implementations
- Add true RAG ingestion pipeline for policy PDFs
- Add cost meter using provider token usage metadata
- Add Sentry or OpenTelemetry tracing
- Add full Slack/Teams webhook auth and command verification
