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
from api.document_endpoints import create_document_router
from api.endpoints import create_router
from api.health_endpoints import create_health_router
from config.settings import Settings
from config.version import APP_NAME, APP_VERSION
from database.session import (
    create_all_tables,
    create_database_engine,
    create_session_factory,
)
from memory.sqlalchemy_conversation_store import SQLAlchemyConversationStore
from services.chunker import TextChunker
from services.document_service import DocumentService
from services.embedding import EmbeddingService
from services.hybrid_retriever import HybridRetriever
from services.llm import LLMService
from services.password_service import PasswordService
from services.pdf_loader import PDFLoader
from services.reranker import LLMReranker
from services.token_service import TokenService
from tools.document_analysis import DocumentAnalysisTool
from tools.list_documents import ListDocumentsTool
from tools.search_documents import SearchDocumentsTool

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

document_service = DocumentService(
    session_factory=session_factory,
    pdf_loader=PDFLoader(),
    chunker=TextChunker(settings.chunk_size, settings.chunk_overlap),
    embedding_service=embedding_service,
    upload_dir=settings.upload_dir,
    max_upload_bytes=settings.max_upload_bytes,
)
hybrid_retriever = HybridRetriever(
    document_service=document_service,
    embedding_service=embedding_service,
    reranker=LLMReranker(llm_service),
    top_k=settings.top_k,
    rerank_candidates=settings.rerank_candidates,
    enable_rerank=settings.enable_llm_rerank,
)

registry = Registry()
registry.register(
    SearchDocumentsTool(
        document_service=document_service,
        retriever=hybrid_retriever,
        llm_service=llm_service,
    )
)
registry.register(
    DocumentAnalysisTool(
        document_service=document_service,
        llm_service=llm_service,
        group_chars=settings.analysis_group_chars,
        max_groups=settings.analysis_max_groups,
    )
)
registry.register(ListDocumentsTool(document_service=document_service))

brain = Brain(
    registry=registry,
    llm_service=llm_service,
    document_catalog=document_service,
)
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

app = FastAPI(title=APP_NAME, version=APP_VERSION)
app.include_router(create_health_router())
app.include_router(
    create_router(
        orchestrator,
        get_current_user=auth_dependencies.get_current_user,
        document_service=document_service,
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
app.include_router(
    create_document_router(
        document_service=document_service,
        get_current_user=auth_dependencies.get_current_user,
    )
)
app.mount("/static", StaticFiles(directory=static_directory), name="static")


@app.get("/", include_in_schema=False)
def serve_frontend() -> FileResponse:
    return FileResponse(static_directory / "index.html")
