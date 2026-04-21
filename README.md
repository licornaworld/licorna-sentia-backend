# Licorna Sentia Backend

Production-ready Django backend for AI-powered parenting support.

## Stack
- Python 3.12+
- Django + DRF + Channels
- PostgreSQL + Redis
- JWT auth (SimpleJWT)
- LiveKit token integration
- Docker Compose

## Project structure
- `src/apps/users`: custom user + auth endpoints
- `src/apps/profiles`: parent and child profiles
- `src/apps/questionnaires`: questionnaire catalogs + responses
- `src/apps/assessments`: scoring rules + snapshots
- `src/apps/chat`: sessions/messages, websocket consumer, AI orchestration
- `src/apps/integrations`: LiveKit integration

## Quickstart (local)
```bash
cp .env.example .env
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_initial_data
python manage.py runserver
```

## Docker
```bash
cp .env.example .env
docker compose up --build
```

## Main API endpoints
- `POST /api/auth/register/`
- `POST /api/auth/login/`
- `POST /api/auth/refresh/`
- `POST /api/auth/logout/`
- `GET /api/auth/me/`
- CRUD `/api/parent-profiles/` and `/api/child-profiles/`
- `GET /api/questionnaires/`
- `POST /api/questionnaire-responses/`
- `GET /api/assessment-snapshots/`
- CRUD `/api/chat-sessions/` + `/api/chat-sessions/{id}/messages/`
- `POST /api/integrations/livekit/token/`
- `GET /api/health/`
- OpenAPI schema `/api/schema/` and Swagger UI `/api/docs/`

## WebSocket chat
Connect to:
`ws://localhost:8000/ws/chat/sessions/<session_id>/?token=<access_token>`

Send:
```json
{"message": "How can I improve bedtime routine?"}
```

The backend persists user + assistant messages and broadcasts assistant reply via Channels.

## Tests
```bash
pytest
```

## Notes
- Chat responses are supportive and non-diagnostic.
- Assessment snapshots provide structured insights, not clinical diagnosis.
- Scoring rules are model-driven for future evolution.
