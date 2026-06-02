import base64
from pathlib import Path
from tempfile import NamedTemporaryFile

from openai import AsyncOpenAI

from src.core.config import settings


class VoiceService:
    def __init__(self) -> None:
        self._client = AsyncOpenAI(api_key=settings.openai_api_key) if settings.openai_api_key else None

    async def speech_to_text(self, audio_bytes: bytes, filename: str = "audio.wav") -> str:
        if not self._client:
            raise RuntimeError("OpenAI API key not configured")
        suffix = Path(filename).suffix or ".wav"
        with NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
            tmp.write(audio_bytes)
            tmp.flush()
            tmp_path = Path(tmp.name)
        try:
            with tmp_path.open("rb") as f:
                transcript = await self._client.audio.transcriptions.create(
                    model=settings.openai_stt_model,
                    file=f,
                )
            return getattr(transcript, "text", "")
        finally:
            tmp_path.unlink(missing_ok=True)

    async def text_to_speech(self, text: str) -> tuple[str, str]:
        if not self._client:
            raise RuntimeError("OpenAI API key not configured")
        with NamedTemporaryFile(delete=False, suffix=".mp3") as tmp:
            tmp_path = Path(tmp.name)
        try:
            async with self._client.audio.speech.with_streaming_response.create(
                model=settings.openai_tts_model,
                voice=settings.openai_tts_voice,
                input=text,
            ) as response:
                await response.stream_to_file(tmp_path)
            data = tmp_path.read_bytes()
            return base64.b64encode(data).decode("utf-8"), "audio/mpeg"
        finally:
            tmp_path.unlink(missing_ok=True)
