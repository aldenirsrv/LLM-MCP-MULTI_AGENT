from pydantic_settings import BaseSettings
from pydantic import Field
import logging

logger = logging.getLogger(__name__)

class Settings(BaseSettings):
    APP_HOST: str = "0.0.0.0"
    APP_PORT: int = 8080
    ENV: str = "local"

    SLACK_SIGNING_SECRET: str | None = Field(default=None)
    SLACK_BOT_TOKEN: str | None = Field(default=None)
    SLACK_APP_TOKEN: str | None = Field(default=None)
    SLACK_DEFAULT_CHANNEL: str = "#agent-demo"

    ENABLE_STREAMING: bool = True
    DATABASE_URL: str | None = None

    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()

# Warn if Slack secrets missing
if not settings.SLACK_SIGNING_SECRET or not settings.SLACK_BOT_TOKEN:
    logger.warning("⚠️ Slack secrets not set — Slack integration will be disabled.")