from fastapi import APIRouter, Depends

from src.api.deps import require_roles
from src.api.schemas import AskRequest
from src.application.services.hr_assistant_service import HRAssistantService
from src.infrastructure.llm.multi_model_router import MultiModelRouter

router = APIRouter(prefix="/assistant", tags=["assistant"])

service = HRAssistantService(MultiModelRouter())


@router.post("/ask")
async def ask(payload: AskRequest, _user: dict = Depends(require_roles("admin", "hr", "employee"))):
    return await service.answer(payload.question, payload.context)
