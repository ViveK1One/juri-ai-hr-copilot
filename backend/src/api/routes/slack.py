from urllib.parse import parse_qs

from fastapi import APIRouter, HTTPException, Request

from src.application.services.hr_assistant_service import HRAssistantService
from src.core.config import settings
from src.integrations.slack.security import verify_slack_signature
from src.infrastructure.llm.multi_model_router import MultiModelRouter

router = APIRouter(prefix="/integrations/slack", tags=["slack"])
service = HRAssistantService(MultiModelRouter())


@router.post("/slash")
async def slack_slash(request: Request):
    raw_body = await request.body()
    timestamp = request.headers.get("x-slack-request-timestamp", "")
    signature = request.headers.get("x-slack-signature", "")
    if not verify_slack_signature(settings.slack_signing_secret, timestamp, signature, raw_body):
        raise HTTPException(status_code=401, detail="Invalid Slack signature")

    form = parse_qs(raw_body.decode("utf-8"))
    text = form.get("text", [""])[0]
    result = await service.answer(text or "Provide HR guidance for an empty question")
    return {"response_type": "ephemeral", "text": result["answer"]}
