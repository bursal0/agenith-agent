from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from agent.brain import Brain
from agent.memory_manager import MemoryManager
from agent.orchestrator import Orchestrator
from agent.registry import Registry
from api.endpoints import create_router
from config.settings import Settings
from services.embedding import EmbeddingService
from services.llm import LLMService
from services.pdf_loader import PDFLoader
from memory.in_memory_conversation_store import InMemoryConversationStore
from tools.document_analysis import DocumentAnalysisTool
from tools.pdf_qa import PDFQATool

settings = Settings()

llm_service = LLMService(settings)
embedding_service = EmbeddingService(settings)
pdf_loader = PDFLoader()

pdf_qa_tool = PDFQATool(
    pdf_loader=pdf_loader,
    embedding_service=embedding_service,
    llm_service=llm_service,
    settings=settings,
)
document_analysis_tool = DocumentAnalysisTool(
    pdf_loader=pdf_loader,
    llm_service=llm_service,
    settings=settings,
)

registry = Registry()
registry.register(pdf_qa_tool)
registry.register(document_analysis_tool)

brain = Brain(registry=registry, llm_service=llm_service)
conversation_store = InMemoryConversationStore()
memory_manager = MemoryManager(
    store=conversation_store,
    max_messages=settings.max_conversation_messages,
)
orchestrator = Orchestrator(
    brain=brain,
    registry=registry,
    max_agent_steps=settings.max_agent_steps,
    memory_manager=memory_manager,
)

static_directory = Path(__file__).parent / "static"

app = FastAPI()
app.include_router(create_router(orchestrator))
app.mount("/static", StaticFiles(directory=static_directory), name="static")


@app.get("/", include_in_schema=False)
def serve_frontend() -> FileResponse:
    return FileResponse(static_directory / "index.html")
