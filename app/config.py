from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # App Metadata
    PROJECT_NAME: str = Field(..., description="The name of the application")

    # Security
    API_KEY_1: str = Field(..., description="The first API key of this service")
    API_KEY_2: str | None = Field(None, description="The second API key of this service, if any")

    # LLM APIs
    OPENAI_API_KEY: str = Field(..., description="The API key for the OpenAI API")

    # Environment
    DEBUG: bool = Field(..., description="Enable or disable debug mode")

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="forbid",
    )


settings = Settings()  # type: ignore
