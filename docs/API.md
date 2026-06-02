# API Documentation

Base URL: `http://localhost:8000`

## Auth
- `POST /api/v1/auth/login`

## Assistant
- `POST /api/v1/assistant/ask`

## Workflow Analyzer
- `POST /api/v1/workflows/analyze`

## Playbook Generator
- `POST /api/v1/playbook/generate`

## Knowledge
- `POST /api/v1/knowledge/upload-policy-pdf`
- `POST /api/v1/knowledge/search`

## Voice
- `POST /api/v1/voice/stt`
- `POST /api/v1/voice/tts`
- `POST /api/v1/voice/meeting-assistant`

## Dashboard
- `GET /api/v1/dashboard/metrics`

## Slack
- `POST /api/v1/integrations/slack/slash`

## Teams
- `POST /api/v1/integrations/teams/messages`

## Health
- `GET /health`

## Metrics
- `GET /metrics`
