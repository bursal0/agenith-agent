from core.base_tool import BaseTool
from models.tool_result import ToolResult


def build_routing_prompt(user_input: str, tools: list[BaseTool]) -> str:
    tool_descriptions = "\n".join(
        f"- {tool.name}: {tool.description}" for tool in tools
    )

    if not tool_descriptions:
        tool_descriptions = "- No tools are available."

    return f"""
You are the routing brain of an AI agent framework.

User request:
{user_input}

Available tools:
{tool_descriptions}

Choose exactly one decision:
- USE_TOOL: use one available tool. Return its exact name in tool_name.
- DIRECT_RESPONSE: answer the user directly when no tool is needed.
- ASK_USER: ask for the missing information required to continue.

Return only valid JSON in one of these formats:
{{
  "decision": "USE_TOOL",
  "tool_name": "an_available_tool_name",
  "response": null
}}

{{
  "decision": "DIRECT_RESPONSE",
  "tool_name": null,
  "response": "your answer"
}}

{{
  "decision": "ASK_USER",
  "tool_name": null,
  "response": "your question"
}}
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
  "tool_name": null,
  "response": "your final response"
}}
""".strip()
