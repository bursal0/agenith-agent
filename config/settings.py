from pydantic import Field, field_validator, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
    )

    gemini_api_key: str
    model_name: str = "gemini-2.5-flash"
    embedding_model_name: str
    chunk_size: int = Field(default=8000, gt=0)
    chunk_overlap: int = Field(default=500, ge=0)
    top_k: int = Field(default=5, gt=0)
    max_agent_steps: int = Field(default=4, ge=1, le=8)
    max_conversation_messages: int = Field(default=10, ge=2, le=50)
    database_url: str = "sqlite:///agenith.db"
    jwt_secret_key: str = Field(min_length=32)
    access_token_expire_minutes: int = Field(default=30, gt=0)
    auth_cookie_name: str = "agenith_access_token"
    auth_cookie_secure: bool = False

    @field_validator(
        "gemini_api_key",
        "model_name",
        "embedding_model_name",
        "database_url",
        "jwt_secret_key",
        "auth_cookie_name",
    )
    @classmethod
    def validate_non_empty_string(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Configuration values must not be empty.")

        return value

    @model_validator(mode="after")
    def validate_chunk_settings(self) -> "Settings":
        if self.chunk_overlap >= self.chunk_size:
            raise ValueError("chunk_overlap must be smaller than chunk_size.")

        return self
