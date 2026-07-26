"""Application configuration for Green AI Gardener."""

from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime settings loaded from environment variables."""

    app_name: str = "Green AI Gardener"
    database_url: str = Field(default="sqlite:///./green_ai_gardener.db", alias="GREEN_AI_DATABASE_URL")
    mqtt_host: str = Field(default="localhost", alias="GREEN_AI_MQTT_HOST")
    mqtt_port: int = Field(default=1883, alias="GREEN_AI_MQTT_PORT")
    mqtt_topic_prefix: str = Field(default="green_ai_gardener", alias="GREEN_AI_MQTT_TOPIC_PREFIX")

    model_config = SettingsConfigDict(populate_by_name=True)


@lru_cache
def get_settings() -> Settings:
    """Return cached settings instance."""

    return Settings()
