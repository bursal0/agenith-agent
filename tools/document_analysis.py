from config.settings import Settings
from core.base_tool import BaseTool
from models.context import Context
from models.tool_arguments import DocumentAnalysisArguments
from models.tool_result import ToolResult
from prompts.document_analysis_prompt import (
    build_chunk_analysis_prompt,
    build_final_analysis_prompt,
)
from services.llm import LLMService
from services.pdf_loader import PDFLoader


class DocumentAnalysisTool(BaseTool):
    name = "document_analysis"
    description = "Analyzes an uploaded PDF document as a whole."
    arguments_model = DocumentAnalysisArguments

    def __init__(
        self,
        pdf_loader: PDFLoader,
        llm_service: LLMService,
        settings: Settings,
    ):
        self._pdf_loader = pdf_loader
        self._llm_service = llm_service
        self._settings = settings

    async def execute(
        self,
        context: Context,
        arguments: DocumentAnalysisArguments,
    ) -> ToolResult:
        if context.pdf_path is None:
            return ToolResult(
                success=False,
                error="A PDF file is required for this request.",
            )

        try:
            text = self._pdf_loader.load(context.pdf_path)
        except Exception as error:
            return ToolResult(
                success=False,
                error=f"Document analysis failed: {error}",
            )

        if not text.strip():
            return ToolResult(
                success=False,
                error="The PDF does not contain readable text.",
            )

        chunks = self._split_text(text)
        analyses = await self._analyze_chunks(arguments.instruction, chunks)
        final_prompt = build_final_analysis_prompt(
            user_request=arguments.instruction,
            analyses=analyses,
        )
        final_answer = await self._llm_service.generate(final_prompt)

        return ToolResult(success=True, output=final_answer)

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

    async def _analyze_chunks(
        self,
        user_request: str,
        chunks: list[str],
    ) -> list[str]:
        analyses: list[str] = []

        for chunk in chunks:
            prompt = build_chunk_analysis_prompt(user_request, chunk)
            analysis = await self._llm_service.generate(prompt)
            analyses.append(analysis)

        return analyses
