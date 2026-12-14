import asyncio

from config.settings import Settings
from models.context import Context
from models.tool_arguments import DocumentAnalysisArguments, PdfQAArguments
from tools.document_analysis import DocumentAnalysisTool
from tools.pdf_qa import PDFQATool


class FakePDFLoader:
    def load(self, path: str) -> str:
        return "Ilk bolum onemli bilgi. Ikinci bolum daha fazla bilgi."


class FakeEmbeddingService:
    def embed_many(self, texts: list[str]) -> list[list[float]]:
        return [[float(index), 0.0] for index, _ in enumerate(texts)]

    def embed(self, text: str) -> list[float]:
        return [0.0, 0.0]


class FakeLLMService:
    def __init__(self):
        self.prompts: list[str] = []

    async def generate(self, prompt: str) -> str:
        self.prompts.append(prompt)
        return "sahte LLM yaniti"


def build_settings() -> Settings:
    return Settings(
        gemini_api_key="test-key",
        embedding_model_name="test-embedding",
        jwt_secret_key="test-secret-key-that-is-at-least-32-bytes-long",
        chunk_size=30,
        chunk_overlap=5,
        top_k=2,
    )


def test_pdf_qa_tool_answers_using_fake_services() -> None:
    llm_service = FakeLLMService()
    tool = PDFQATool(
        FakePDFLoader(),
        FakeEmbeddingService(),
        llm_service,
        build_settings(),
    )

    result = asyncio.run(
        tool.execute(
            Context(user_input="Ana fikir ne?", pdf_path="test.pdf"),
            PdfQAArguments(question="Ana fikir ne?"),
        )
    )

    assert result.success is True
    assert result.output == "sahte LLM yaniti"
    assert "Ana fikir ne?" in llm_service.prompts[0]


def test_document_analysis_tool_analyzes_chunks_and_combines_them() -> None:
    llm_service = FakeLLMService()
    tool = DocumentAnalysisTool(FakePDFLoader(), llm_service, build_settings())

    result = asyncio.run(
        tool.execute(
            Context(user_input="Belgeyi ozetle.", pdf_path="test.pdf"),
            DocumentAnalysisArguments(instruction="Belgeyi ozetle."),
        )
    )

    assert result.success is True
    assert len(llm_service.prompts) > 1


def test_pdf_tools_require_a_pdf_path() -> None:
    tool = PDFQATool(
        FakePDFLoader(),
        FakeEmbeddingService(),
        FakeLLMService(),
        build_settings(),
    )

    result = asyncio.run(
        tool.execute(
            Context(user_input="Soru"),
            PdfQAArguments(question="Soru"),
        )
    )

    assert result.success is False
    assert result.error == "A PDF file is required for this request."
