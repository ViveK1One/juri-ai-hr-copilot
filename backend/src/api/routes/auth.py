from fastapi import APIRouter

from src.api.schemas import LoginRequest, TokenResponse
from src.core.security import create_access_token

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login", response_model=TokenResponse)
async def login(payload: LoginRequest) -> TokenResponse:
    role = "admin" if payload.email.endswith("@company.com") else "employee"
    token = create_access_token(subject=payload.email, role=role)
    return TokenResponse(access_token=token)
