import os
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "民族志纪录片剪辑会议系统"
    API_V1_PREFIX: str = "/api/v1"

    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-4")
    WHISPER_MODEL: str = os.getenv("WHISPER_MODEL", "base")

    PYANNOTE_AUTH_TOKEN: str = os.getenv("PYANNOTE_AUTH_TOKEN", "")

    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./montage.db")

    SMTP_HOST: str = os.getenv("SMTP_HOST", "smtp.gmail.com")
    SMTP_PORT: int = int(os.getenv("SMTP_PORT", "587"))
    SMTP_USER: str = os.getenv("SMTP_USER", "")
    SMTP_PASSWORD: str = os.getenv("SMTP_PASSWORD", "")
    SMTP_FROM_EMAIL: str = os.getenv("SMTP_FROM_EMAIL", "")

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
