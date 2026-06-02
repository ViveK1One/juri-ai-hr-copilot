from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from prometheus_fastapi_instrumentator import Instrumentator

from src.api.routes.auth import router as auth_router
from src.api.routes.dashboard import router as dashboard_router
from src.api.routes.hr_assistant import router as assistant_router
from src.api.routes.knowledge import router as knowledge_router
from src.api.routes.playbook import router as playbook_router
from src.api.routes.slack import router as slack_router
from src.api.routes.teams import router as teams_router
from src.api.routes.voice import router as voice_router
from src.api.routes.workflows import router as workflows_router
from src.core.config import settings
from src.infrastructure.db.init_db import init_db
from src.infrastructure.db.session import engine
from src.observability.audit import AuditLogger

app = FastAPI(title="Juri AI Backend", version="0.1.0")
audit_logger = AuditLogger()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[x.strip() for x in settings.cors_origins.split(",") if x.strip()],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router, prefix="/api/v1")
app.include_router(assistant_router, prefix="/api/v1")
app.include_router(workflows_router, prefix="/api/v1")
app.include_router(playbook_router, prefix="/api/v1")
app.include_router(knowledge_router, prefix="/api/v1")
app.include_router(voice_router, prefix="/api/v1")
app.include_router(dashboard_router, prefix="/api/v1")
app.include_router(slack_router, prefix="/api/v1")
app.include_router(teams_router, prefix="/api/v1")

Instrumentator().instrument(app).expose(app)


@app.on_event("startup")
async def on_startup() -> None:
    try:
        await init_db(engine)
    except Exception:  # noqa: BLE001
        # Allow local/dev startup without a running Postgres instance.
        pass


@app.middleware("http")
async def audit_middleware(request: Request, call_next):
    response = await call_next(request)
    audit_logger.log(
        actor=request.headers.get("x-user", "anonymous"),
        action=f"{request.method} {request.url.path}",
        detail={"status_code": response.status_code},
    )
    return response


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}
