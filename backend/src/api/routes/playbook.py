from datetime import datetime
from pathlib import Path

from fastapi import APIRouter, Depends

from src.api.deps import require_roles
from src.api.schemas import WorkflowAnalyzeRequest
from src.application.services.hr_assistant_service import HRAssistantService
from src.infrastructure.llm.multi_model_router import MultiModelRouter

router = APIRouter(prefix="/playbook", tags=["playbook"])
service = HRAssistantService(MultiModelRouter())


@router.post("/generate")
async def generate(payload: WorkflowAnalyzeRequest, _user: dict = Depends(require_roles("admin", "hr"))):
    prompt = (
        "Create an open HR AI adoption playbook in markdown with sections: goals, guardrails, "
        "workflows, prompts, governance, metrics, rollout roadmap.\n\n"
        f"{payload.workflow_text}"
    )
    result = await service.answer(prompt)
    md = result["answer"]
    docs_dir = Path("docs")
    docs_dir.mkdir(parents=True, exist_ok=True)
    file_path = docs_dir / f"playbook-{datetime.utcnow().strftime('%Y%m%d-%H%M%S')}.md"
    file_path.write_text(md, encoding="utf-8")
    return {"path": str(file_path), "provider": result["provider"]}
