from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from agent.brain import Brain
from agent.memory_manager import MemoryManager
from agent.orchestrator import Orchestrator
from agent.registry import Registry
from api.auth_dependencies import AuthDependencies
from api.auth_endpoints import create_auth_router
from api.conversation_endpoints import create_conversation_router
from api.endpoints import create_router
from config.settings import Settings
from database.session import (
    create_all_tables,
    create_database_engine,
    create_session_factory,
)
from memory.sqlalchemy_conversation_store import SQLAlchemyConversationStore
from services.embedding import EmbeddingService
from services.llm import LLMService
from services.password_service import PasswordService
from services.pdf_loader import PDFLoader
from services.token_service import TokenService
from tools.document_analysis import DocumentAnalysisTool
from tools.pdf_qa import PDFQATool

settings = Settings()

database_engine = create_database_engine(settings.database_url)
create_all_tables(database_engine)
session_factory = create_session_factory(database_engine)
password_service = PasswordService()
token_service = TokenService(
    secret_key=settings.jwt_secret_key,
    access_token_expire_minutes=settings.access_token_expire_minutes,
)
auth_dependencies = AuthDependencies(
    session_factory=session_factory,
    token_service=token_service,
    cookie_name=settings.auth_cookie_name,
)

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
conversation_store = SQLAlchemyConversationStore(session_factory)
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
app.include_router(
    create_router(
        orchestrator,
        get_current_user=auth_dependencies.get_current_user,
    )
)
app.include_router(
    create_auth_router(
        session_factory=session_factory,
        password_service=password_service,
        token_service=token_service,
        cookie_name=settings.auth_cookie_name,
        cookie_secure=settings.auth_cookie_secure,
        access_token_expire_minutes=settings.access_token_expire_minutes,
    )
)
app.include_router(
    create_conversation_router(
        session_factory=session_factory,
        get_current_user=auth_dependencies.get_current_user,
    )
)
app.mount("/static", StaticFiles(directory=static_directory), name="static")


@app.get("/", include_in_schema=False)
def serve_frontend() -> FileResponse:
    return FileResponse(static_directory / "index.html")
