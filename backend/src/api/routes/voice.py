from fastapi import APIRouter, Depends, File, HTTPException, UploadFile

from src.api.deps import require_roles
from src.api.schemas import VoiceRequest, VoiceSynthesisResponse, VoiceTranscriptResponse
from src.application.services.voice_service import VoiceService

router = APIRouter(prefix="/voice", tags=["voice"])
voice_service = VoiceService()


@router.post("/stt", response_model=VoiceTranscriptResponse)
async def speech_to_text(
    audio: UploadFile = File(...), _user: dict = Depends(require_roles("admin", "hr", "employee"))
):
    try:
        transcript = await voice_service.speech_to_text(await audio.read(), audio.filename or "audio.wav")
        return VoiceTranscriptResponse(transcript=transcript)
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(status_code=400, detail=f"STT failed: {exc}") from exc


@router.post("/tts", response_model=VoiceSynthesisResponse)
async def text_to_speech(payload: VoiceRequest, _user: dict = Depends(require_roles("admin", "hr", "employee"))):
    try:
        audio_base64, content_type = await voice_service.text_to_speech(payload.text)
        return VoiceSynthesisResponse(audio_base64=audio_base64, content_type=content_type)
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(status_code=400, detail=f"TTS failed: {exc}") from exc


@router.post("/meeting-assistant")
async def meeting_assistant(payload: VoiceRequest, _user: dict = Depends(require_roles("admin", "hr"))):
    return {
        "summary": f"Meeting assistant mode scaffolded for text: {payload.text[:120]}",
        "actions": ["Extract decisions", "Capture blockers", "Propose HR follow-ups"],
    }
