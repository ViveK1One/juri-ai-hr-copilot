from fastapi import APIRouter, Depends

from src.api.deps import require_roles
from src.api.schemas import WorkflowAnalyzeRequest
from src.application.services.hr_assistant_service import HRAssistantService
from src.infrastructure.llm.multi_model_router import MultiModelRouter

router = APIRouter(prefix="/workflows", tags=["workflows"])
service = HRAssistantService(MultiModelRouter())


@router.post("/analyze")
async def analyze(payload: WorkflowAnalyzeRequest, _user: dict = Depends(require_roles("admin", "hr"))):
    prompt = (
        "Analyze this HR workflow. Identify manual bottlenecks, automation opportunities, "
        "risk controls, expected time savings, and a phased implementation plan.\n\n"
        f"{payload.workflow_text}"
    )
    return await service.answer(prompt)
