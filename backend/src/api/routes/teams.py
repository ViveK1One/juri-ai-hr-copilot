from fastapi import APIRouter, HTTPException, Request
from pydantic import BaseModel

from src.application.services.hr_assistant_service import HRAssistantService
from src.infrastructure.llm.multi_model_router import MultiModelRouter

router = APIRouter(prefix="/integrations/teams", tags=["teams"])
service = HRAssistantService(MultiModelRouter())


class TeamsMessage(BaseModel):
    type: str | None = None
    text: str | None = None


@router.post("/messages")
async def teams_messages(request: Request, activity: TeamsMessage):
    # In production, validate the bearer token with botframework connector auth.
    auth_header = request.headers.get("authorization", "")
    if not auth_header.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing bearer token")

    result = await service.answer(activity.text or "Provide HR help")
    return {
        "type": "message",
        "text": result["answer"],
    }
