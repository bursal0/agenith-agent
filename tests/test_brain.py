import asyncio

import pytest

from agent.brain import Brain
from agent.registry import Registry
from core.exceptions import InvalidBrainResponseError
from models.context import Context


class FakeLLMService:
    def __init__(self, response: str):
        self.response = response

    async def generate(self, prompt: str) -> str:
        return self.response


def test_brain_accepts_json_inside_a_markdown_code_block() -> None:
    raw_response = """```json
{
  \"decision\": \"DIRECT_RESPONSE\",
  \"tool_name\": null,
  \"response\": \"Merhaba\"
}
```"""
    brain = Brain(Registry(), FakeLLMService(raw_response))

    response = asyncio.run(brain.think(Context(user_input="Selam")))

    assert response.response == "Merhaba"


def test_brain_rejects_invalid_json() -> None:
    brain = Brain(Registry(), FakeLLMService("bu json degil"))

    with pytest.raises(InvalidBrainResponseError):
        asyncio.run(brain.think(Context(user_input="Selam")))
