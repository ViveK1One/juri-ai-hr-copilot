from fastapi import APIRouter, Depends

from src.api.deps import require_roles

router = APIRouter(prefix="/dashboard", tags=["dashboard"])


@router.get("/metrics")
async def management_metrics(_user: dict = Depends(require_roles("admin", "hr"))):
    return {
        "usage": {"daily_active_users": 34, "weekly_questions": 412},
        "satisfaction": {"avg_score": 4.4, "response_rate": 0.62},
        "roadmap_recommendations": [
            "Automate onboarding checklist reminders",
            "Launch policy copilot in Slack pilot for managers",
            "Add multilingual support for distributed teams",
        ],
    }
