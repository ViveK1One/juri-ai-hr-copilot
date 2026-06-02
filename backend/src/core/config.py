from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Juri AI Backend"
    environment: str = "dev"
    debug: bool = True
    jwt_secret: str = "change-me"
    jwt_algorithm: str = "HS256"
    jwt_exp_minutes: int = 60

    postgres_dsn: str = "postgresql+asyncpg://juri:juri@postgres:5432/juri_ai"
    chroma_host: str = "chroma"
    chroma_port: int = 8000

    openai_api_key: str = ""
    anthropic_api_key: str = ""
    gemini_api_key: str = ""

    default_model_provider: str = "openai"
    fallback_order: str = "openai,anthropic,gemini"
    openai_text_model: str = "gpt-4o-mini"
    anthropic_text_model: str = "claude-sonnet-4-5"
    gemini_text_model: str = "gemini-2.5-flash"
    openai_stt_model: str = "gpt-4o-mini-transcribe"
    openai_tts_model: str = "gpt-4o-mini-tts"
    openai_tts_voice: str = "coral"
    slack_signing_secret: str = ""
    teams_app_id: str = ""
    teams_app_password: str = ""
    cors_origins: str = "http://localhost:5173,http://127.0.0.1:5173"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


settings = Settings()
