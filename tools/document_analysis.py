import asyncio
import math

from core.base_tool import BaseTool
from database.models import Document
from models.context import Context
from models.retrieval import StoredChunk
from models.tool_arguments import DocumentAnalysisArguments
from models.tool_result import ToolResult
from prompts.document_analysis_prompt import (
    build_chunk_analysis_prompt,
    build_final_analysis_prompt,
)
from services.document_service import DocumentService
from services.llm import LLMService
from tools.document_scope import describe_documents

MAX_PARALLEL_MAP_CALLS = 4


class DocumentAnalysisTool(BaseTool):
    """Whole-document map-reduce analysis over chunks stored in the library.

    Chunks are merged into at most ``max_groups`` groups (each roughly
    ``group_chars`` long, growing for very large documents) so the number of
    LLM calls stays bounded: one per group plus one final combine call.
    """

    name = "document_analysis"
    description = (
        "Analyzes whole documents from the user's library: summaries, overviews, "
        "key points, structure, or any instruction that needs the full text "
        "rather than a few passages."
    )
    arguments_model = DocumentAnalysisArguments

    def __init__(
        self,
        document_service: DocumentService,
        llm_service: LLMService,
        group_chars: int,
        max_groups: int,
    ):
        self._document_service = document_service
        self._llm_service = llm_service
        self._group_chars = group_chars
        self._max_groups = max_groups

    async def execute(
        self,
        context: Context,
        arguments: DocumentAnalysisArguments,
    ) -> ToolResult:
        if context.user_id is None:
            return ToolResult(success=False, error="A signed-in user is required.")

        library = self._document_service.list_for_user(context.user_id)
        documents, error = self._resolve_documents(library, context, arguments)
        if error is not None:
            return ToolResult(success=False, error=error)

        chunks = self._document_service.load_chunks(
            context.user_id,
            [document.id for document in documents],
        )
        if not chunks:
            return ToolResult(
                success=False,
                error="The selected document does not contain readable text.",
            )

        groups = self._group_chunks(chunks)
        if len(groups) == 1:
            answer = await self._llm_service.generate(
                build_chunk_analysis_prompt(arguments.instruction, groups[0])
            )
        else:
            analyses = await self._analyze_groups(arguments.instruction, groups)
            answer = await self._llm_service.generate(
                build_final_analysis_prompt(arguments.instruction, analyses)
            )

        names = ", ".join(document.filename for document in documents)
        pages = sum(document.page_count for document in documents)
        return ToolResult(
            success=True,
            output={
                "answer": answer,
                "documents": [
                    {"id": document.id, "filename": document.filename}
                    for document in documents
                ],
            },
            summary=f"Analyzed {names} ({pages} pages, {len(groups)} sections)",
        )

    @staticmethod
    def _resolve_documents(
        library: list[Document],
        context: Context,
        arguments: DocumentAnalysisArguments,
    ) -> tuple[list[Document], str | None]:
        if not library:
            return [], "The user's document library is empty. Ask them to upload a PDF."

        by_id = {document.id: document for document in library}

        if arguments.document_id is not None:
            document = by_id.get(arguments.document_id)
            if document is None:
                return [], (
                    f"Document id={arguments.document_id} was not found. "
                    f"{describe_documents(library)}"
                )
            return [document], None

        scoped = [by_id[item] for item in context.document_ids if item in by_id]
        if scoped:
            return scoped, None

        if len(library) == 1:
            return library, None

        return [], (
            "Several documents are available; call document_analysis again with "
            f"a document_id or ask the user which one. {describe_documents(library)}"
        )

    def _group_chunks(self, chunks: list[StoredChunk]) -> list[str]:
        blocks = [
            f"[{chunk.filename}, page {chunk.page}]\n{chunk.text}" for chunk in chunks
        ]
        total_chars = sum(len(block) for block in blocks)
        largest = max(len(block) for block in blocks)
        # Every closed group holds more than total / max_groups characters,
        # which guarantees at most max_groups groups.
        target = max(
            self._group_chars,
            math.ceil(total_chars / self._max_groups) + largest,
        )
        groups: list[str] = []
        current: list[str] = []
        current_size = 0

        for block in blocks:
            if current and current_size + len(block) > target:
                groups.append("\n\n".join(current))
                current, current_size = [], 0
            current.append(block)
            current_size += len(block)

        if current:
            groups.append("\n\n".join(current))

        return groups

    async def _analyze_groups(self, instruction: str, groups: list[str]) -> list[str]:
        semaphore = asyncio.Semaphore(MAX_PARALLEL_MAP_CALLS)

        async def analyze(group: str) -> str:
            async with semaphore:
                return await self._llm_service.generate(
                    build_chunk_analysis_prompt(instruction, group)
                )

        return list(await asyncio.gather(*(analyze(group) for group in groups)))
