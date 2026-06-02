from pydantic import BaseModel, EmailStr


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class AskRequest(BaseModel):
    question: str
    context: str = ""


class WorkflowAnalyzeRequest(BaseModel):
    workflow_text: str


class VoiceRequest(BaseModel):
    text: str


class VoiceTranscriptResponse(BaseModel):
    transcript: str


class VoiceSynthesisResponse(BaseModel):
    audio_base64: str
    content_type: str
