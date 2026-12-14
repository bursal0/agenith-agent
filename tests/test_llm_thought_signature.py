from google.genai import types

from models.tool_call import ToolCall
from services.llm import LLMService


def test_parse_parts_keeps_thought_signature_and_skips_thoughts():
    response = types.GenerateContentResponse(
        candidates=[
            types.Candidate(
                content=types.Content(
                    role="model",
                    parts=[
                        types.Part(text="internal reasoning", thought=True),
                        types.Part(
                            function_call=types.FunctionCall(
                                id="c1", name="search_documents", args={"question": "q"}
                            ),
                            thought_signature=b"sig-123",
                        ),
                    ],
                )
            )
        ]
    )

    tool_calls, text = LLMService._parse_parts(response)

    assert text is None
    assert tool_calls == [
        ToolCall(
            call_id="c1",
            name="search_documents",
            arguments={"question": "q"},
            thought_signature=b"sig-123",
        )
    ]


def test_parse_parts_returns_visible_text():
    response = types.GenerateContentResponse(
        candidates=[
            types.Candidate(
                content=types.Content(
                    role="model", parts=[types.Part(text="Merhaba "), types.Part(text="dünya")]
                )
            )
        ]
    )

    assert LLMService._parse_parts(response) == ([], "Merhaba dünya")
