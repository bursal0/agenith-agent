from models.conversation_state import ConversationMessage
from models.tool_result import ToolResult


def build_routing_prompt(
    user_input: str,
    conversation_messages: list[ConversationMessage],
) -> str:
    history = "\n".join(
        f"{message.role.value}: {message.content}"
        for message in conversation_messages
    )

    if not history:
        history = "No prior conversation is available."

    return f"""
You are the routing brain of an AI agent framework.

Conversation history:
{history}

Current user request:
{user_input}

Use an available function when it is required to fulfil the request.
If no function is needed, answer the user directly in plain text.
If a required detail is missing, ask the user a concise question in plain text.
""".strip()


def build_response_prompt(user_input: str, tool_result: ToolResult) -> str:
    result_content = tool_result.output if tool_result.success else tool_result.error

    return f"""
You are the response brain of an AI agent framework.

User request:
{user_input}

Tool result:
{result_content}

Create a clear final response for the user based only on the tool result.
Do not invent information that is not present in the tool result.
Do not select or request another tool.

Return only valid JSON in this format:
{{
  "decision": "DIRECT_RESPONSE",
  "tool_call": null,
  "response": "your final response"
}}
""".strip()
