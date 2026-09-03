from config.settings import Settings
from core.base_tool import BaseTool
from models.context import Context
from models.tool_arguments import PdfQAArguments
from models.tool_result import ToolResult
from prompts.pdf_qa_prompt import build_pdf_qa_prompt
from services.embedding import EmbeddingService
from services.llm import LLMService
from services.pdf_loader import PDFLoader
from services.vector_store import VectorStore


class PDFQATool(BaseTool):
    name = "pdf_qa"
    description = "Answers questions about an uploaded PDF document."
    arguments_model = PdfQAArguments

    def __init__(
        self,
        pdf_loader: PDFLoader,
        embedding_service: EmbeddingService,
        llm_service: LLMService,
        settings: Settings,
    ):
        self._pdf_loader = pdf_loader
        self._embedding_service = embedding_service
        self._llm_service = llm_service
        self._settings = settings

    async def execute(
        self,
        context: Context,
        arguments: PdfQAArguments,
    ) -> ToolResult:
        if context.pdf_path is None:
            return ToolResult(
                success=False,
                error="A PDF file is required for this request.",
            )

        try:
            text = self._pdf_loader.load(context.pdf_path)
            if not text.strip():
                return ToolResult(
                    success=False,
                    error="The PDF does not contain readable text.",
                )

            chunks = self._split_text(text)
            embeddings = self._embedding_service.embed_many(chunks)

            vector_store = VectorStore()
            vector_store.build(embeddings, chunks)

            query_embedding = self._embedding_service.embed(arguments.question)
            relevant_chunks = vector_store.search(
                query_embedding,
                k=self._settings.top_k,
            )
            prompt = build_pdf_qa_prompt(
                question=arguments.question,
                relevant_chunks=relevant_chunks,
            )
        except Exception as error:
            return ToolResult(
                success=False,
                error=f"PDF question answering failed: {error}",
            )

        answer = await self._llm_service.generate(prompt)

        return ToolResult(success=True, output=answer)

    def _split_text(self, text: str) -> list[str]:
        chunks: list[str] = []
        start = 0

        while start < len(text):
            end = start + self._settings.chunk_size
            chunk = text[start:end].strip()

            if chunk:
                chunks.append(chunk)

            start = end - self._settings.chunk_overlap

        return chunks
