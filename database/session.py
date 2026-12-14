from collections.abc import Callable

from sqlalchemy import Engine, create_engine, inspect, text
from sqlalchemy.orm import Session, sessionmaker

from database.models import Base

SessionFactory = Callable[[], Session]


def create_database_engine(database_url: str) -> Engine:
    """Create an engine for a configured database URL.

    SQLite needs this option because FastAPI can handle one request through
    different threads during local development.
    """
    connect_args = {"check_same_thread": False} if database_url.startswith(
        "sqlite"
    ) else {}
    return create_engine(database_url, connect_args=connect_args)


def create_session_factory(engine: Engine) -> SessionFactory:
    """Create request-scoped SQLAlchemy sessions without expiring saved rows."""
    return sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)


def create_all_tables(engine: Engine) -> None:
    """Create the current schema in a new local database.

    This bootstrap helper is adequate before schema migrations are introduced.
    """
    Base.metadata.create_all(engine)
    apply_lightweight_migrations(engine)


def apply_lightweight_migrations(engine: Engine) -> None:
    """Upgrade databases created by older versions in an idempotent way.

    ``create_all`` creates missing tables but never adds columns to tables
    that already exist, so new nullable columns are added here explicitly.
    """
    inspector = inspect(engine)
    if "messages" not in inspector.get_table_names():
        return

    columns = {column["name"] for column in inspector.get_columns("messages")}
    if "meta" not in columns:
        with engine.begin() as connection:
            connection.execute(text("ALTER TABLE messages ADD COLUMN meta JSON"))
