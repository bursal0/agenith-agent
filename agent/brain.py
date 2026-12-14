from typing import Protocol

from agent.registry import Registry
from core.exceptions import InvalidBrainResponseError
from database.models import Document
from models.agent_run_state import AgentRunState
from models.brain_response import BrainResponse, DecisionType
from models.context import Context
from models.conversation_state import ConversationState
from prompts.brain_prompt import LibraryEntry, build_routing_prompt
from services.llm import LLMService


class DocumentCatalog(Protocol):
    """Anything that can list a user's documents (e.g. DocumentService)."""

    def list_for_user(self, user_id: int) -> list[Document]: ...


class Brain:
    def __init__(
        self,
        registry: Registry,
        llm_service: LLMService,
        document_catalog: DocumentCatalog | None = None,
    ):
        self._registry = registry
        self._llm_service = llm_service
        self._document_catalog = document_catalog

    async def think(
        self,
        context: Context,
        run_state: AgentRunState,
        conversation: ConversationState,
    ) -> BrainResponse:
        response = await self._llm_service.generate_with_tools(
            prompt=self._build_routing_prompt(context, conversation),
            tool_definitions=self._registry.list_definitions(),
            executions=run_state.executions,
        )

        # The runtime executes one tool per step. If the model requests
        # parallel calls, run the first one; the model sees its result on the
        # next turn and can request the others again.
        if response.tool_calls:
            return BrainResponse(
                decision=DecisionType.USE_TOOL,
                tool_call=response.tool_calls[0],
            )

        if response.text is None or not response.text.strip():
            raise InvalidBrainResponseError("LLM returned an empty direct response.")

        return BrainResponse(
            decision=DecisionType.DIRECT_RESPONSE,
            response=response.text,
        )

    def _build_routing_prompt(
        self,
        context: Context,
        conversation: ConversationState,
    ) -> str:
        return build_routing_prompt(
            user_input=context.user_input,
            conversation_messages=conversation.messages,
            library=self._load_library(context),
            scope_ids=context.document_ids,
        )

    def _load_library(self, context: Context) -> list[LibraryEntry]:
        if self._document_catalog is None or context.user_id is None:
            return []

        return [
            LibraryEntry(
                id=document.id,
                filename=document.filename,
                page_count=document.page_count,
            )
            for document in self._document_catalog.list_for_user(context.user_id)
        ]
