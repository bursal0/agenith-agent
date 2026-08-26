from pydantic import BaseModel, field_validator


class AskRequest(BaseModel):
    message: str

    @field_validator("message")
    @classmethod
    def validate_message(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("message must not be empty.")

        return value


class AskResponse(BaseModel):
    response: str
