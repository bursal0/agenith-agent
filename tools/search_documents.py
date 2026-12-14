import re

from core.base_tool import BaseTool
from models.context import Context
from models.retrieval import RetrievedChunk
from models.tool_arguments import SearchDocumentsArguments
from models.tool_result import ToolResult
from prompts.search_documents_prompt import build_search_answer_prompt
from services.document_service import DocumentService
from services.hybrid_retriever import HybridRetriever
from services.llm import LLMService
from tools.document_scope import describe_documents, narrow_scope

SNIPPET_CHARS = 300
NOT_FOUND_ANSWER = (
    "No relevant passages were found in the documents for this question."
)


class SearchDocumentsTool(BaseTool):
    name = "search_documents"
    description = (
        "Answers a specific question from the user's uploaded PDF library using "
        "hybrid search (BM25 + embeddings) and LLM reranking. Returns an answer "
        "with numbered [n] citations and the cited sources."
    )
    arguments_model = SearchDocumentsArguments

    def __init__(
        self,
        document_service: DocumentService,
        retriever: HybridRetriever,
        llm_service: LLMService,
    ):
        self._document_service = document_service
        self._retriever = retriever
        self._llm_service = llm_service

    async def execute(
        self,
        context: Context,
        arguments: SearchDocumentsArguments,
    ) -> ToolResult:
        if context.user_id is None:
            return ToolResult(success=False, error="A signed-in user is required.")

        library = self._document_service.list_for_user(context.user_id)
        if not library:
            return ToolResult(
                success=False,
                error="The user's document library is empty. Ask them to upload a PDF.",
            )

        owned_ids = {document.id for document in library}
        scope = narrow_scope(arguments.document_ids, context.document_ids)
        if scope and not owned_ids.intersection(scope):
            return ToolResult(
                success=False,
                error=(
                    "The requested documents do not exist. "
                    f"{describe_documents(library)}"
                ),
            )

        passages = await self._retriever.retrieve(
            context.user_id,
            arguments.question,
            [document_id for document_id in scope if document_id in owned_ids] or None,
        )
        if not passages:
            return ToolResult(
                success=True,
                output={"answer": NOT_FOUND_ANSWER, "sources": []},
                summary="No relevant passages found",
            )

        answer = await self._llm_service.generate(
            build_search_answer_prompt(arguments.question, passages)
        )

        return ToolResult(
            success=True,
            output={
                "answer": answer,
                "sources": [
                    self._to_source(index, passage)
                    for index, passage in enumerate(passages, start=1)
                ],
            },
            summary=f"{len(passages)} passages retrieved",
        )

    @staticmethod
    def _to_source(index: int, passage: RetrievedChunk) -> dict[str, object]:
        snippet = re.sub(r"\s+", " ", passage.text).strip()
        if len(snippet) > SNIPPET_CHARS:
            snippet = snippet[: SNIPPET_CHARS - 1].rstrip() + "…"

        return {
            "index": index,
            "document_id": passage.document_id,
            "filename": passage.filename,
            "page": passage.page,
            "snippet": snippet,
            "score": passage.score,
        }
