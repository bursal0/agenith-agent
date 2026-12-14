from sqlalchemy.exc import IntegrityError

from database.models import Conversation, Message, User
from database.session import (
    create_all_tables,
    create_database_engine,
    create_session_factory,
)


def build_session_factory(database_path):
    engine = create_database_engine(f"sqlite:///{database_path}")
    create_all_tables(engine)
    return create_session_factory(engine)


def test_user_conversation_and_messages_are_persisted_with_relationships(
    tmp_path,
) -> None:
    session_factory = build_session_factory(tmp_path / "agenith-test.db")

    with session_factory() as session:
        user = User(
            email="ahmet@example.com",
            password_hash="not-a-real-password-hash",
        )
        conversation = Conversation(
            session_id="agent-design-session",
            title="Agent tasarımı",
        )
        conversation.messages.extend(
            [
                Message(role="user", content="Agent loop nedir?"),
                Message(role="assistant", content="Kontrollü karar döngüsüdür."),
            ]
        )
        user.conversations.append(conversation)
        session.add(user)
        session.commit()

        assert user.id is not None
        assert conversation.user_id == user.id
        assert [message.role for message in conversation.messages] == [
            "user",
            "assistant",
        ]


def test_email_must_be_unique_in_the_database(tmp_path) -> None:
    session_factory = build_session_factory(tmp_path / "agenith-test.db")

    with session_factory() as session:
        session.add(
            User(email="ahmet@example.com", password_hash="first-password-hash")
        )
        session.commit()

        session.add(
            User(email="ahmet@example.com", password_hash="second-password-hash")
        )

        try:
            session.commit()
        except IntegrityError:
            session.rollback()
        else:
            raise AssertionError("The database accepted a duplicate email.")


def test_create_all_tables_adds_meta_column_to_an_old_messages_table(tmp_path) -> None:
    from sqlalchemy import inspect, text

    engine = create_database_engine(f"sqlite:///{tmp_path / 'old.db'}")
    with engine.begin() as connection:
        connection.execute(
            text(
                "CREATE TABLE messages (id INTEGER PRIMARY KEY, "
                "conversation_id INTEGER, role VARCHAR(20), content VARCHAR, "
                "created_at DATETIME)"
            )
        )
        connection.execute(
            text("INSERT INTO messages (conversation_id, role, content) VALUES (1, 'user', 'eski')")
        )

    create_all_tables(engine)
    create_all_tables(engine)  # idempotent

    columns = {column["name"] for column in inspect(engine).get_columns("messages")}
    assert "meta" in columns
    with engine.connect() as connection:
        assert connection.execute(text("SELECT content, meta FROM messages")).one() == (
            "eski",
            None,
        )
    assert {"documents", "document_chunks"} <= set(inspect(engine).get_table_names())
