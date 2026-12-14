from datetime import timedelta

import pytest
from sqlalchemy.exc import IntegrityError

from core.exceptions import (
    EmailAlreadyRegisteredError,
    InvalidAccessTokenError,
    InvalidCredentialsError,
)
from database.session import (
    create_all_tables,
    create_database_engine,
    create_session_factory,
)
from models.auth_schemas import LoginRequest, RegisterRequest
from repositories.user_repository import UserRepository
from services.auth_service import AuthService
from services.password_service import PasswordService
from services.token_service import TokenService

TEST_SECRET_KEY = "test-secret-key-that-is-at-least-32-bytes-long"


def build_auth_service(database_path) -> AuthService:
    engine = create_database_engine(f"sqlite:///{database_path}")
    create_all_tables(engine)
    session = create_session_factory(engine)()
    return AuthService(
        session=session,
        user_repository=UserRepository(session),
        password_service=PasswordService(),
    )


def test_register_hashes_the_password_and_persists_the_user(tmp_path) -> None:
    service = build_auth_service(tmp_path / "agenith-test.db")
    request = RegisterRequest(
        email="Ahmet@Example.com",
        password="correct-horse-battery-staple",
    )

    user = service.register(request)

    assert user.email == "ahmet@example.com"
    assert user.password_hash != request.password
    assert PasswordService().verify(request.password, user.password_hash)


def test_register_rejects_an_existing_email(tmp_path) -> None:
    service = build_auth_service(tmp_path / "agenith-test.db")
    request = RegisterRequest(
        email="ahmet@example.com",
        password="correct-horse-battery-staple",
    )
    service.register(request)

    with pytest.raises(EmailAlreadyRegisteredError):
        service.register(request)


def test_register_maps_a_database_uniqueness_race_to_domain_error(
    tmp_path,
) -> None:
    engine = create_database_engine(f"sqlite:///{tmp_path / 'agenith-test.db'}")
    create_all_tables(engine)
    session = create_session_factory(engine)()

    class RacingUserRepository:
        def get_by_email(self, email: str):
            return None

        def create(self, email: str, password_hash: str):
            raise IntegrityError("insert", {}, Exception("unique constraint"))

    service = AuthService(
        session=session,
        user_repository=RacingUserRepository(),
        password_service=PasswordService(),
    )

    with pytest.raises(EmailAlreadyRegisteredError):
        service.register(
            RegisterRequest(
                email="ahmet@example.com",
                password="correct-horse-battery-staple",
            )
        )


def test_authenticate_returns_the_user_for_correct_credentials(tmp_path) -> None:
    service = build_auth_service(tmp_path / "agenith-test.db")
    service.register(
        RegisterRequest(
            email="ahmet@example.com",
            password="correct-horse-battery-staple",
        )
    )

    user = service.authenticate(
        LoginRequest(
            email="ahmet@example.com",
            password="correct-horse-battery-staple",
        )
    )

    assert user.email == "ahmet@example.com"


@pytest.mark.parametrize(
    ("email", "password"),
    [
        ("unknown@example.com", "correct-horse-battery-staple"),
        ("ahmet@example.com", "wrong-password"),
    ],
)
def test_authenticate_returns_the_same_error_for_invalid_credentials(
    tmp_path,
    email: str,
    password: str,
) -> None:
    service = build_auth_service(tmp_path / "agenith-test.db")
    service.register(
        RegisterRequest(
            email="ahmet@example.com",
            password="correct-horse-battery-staple",
        )
    )

    with pytest.raises(InvalidCredentialsError):
        service.authenticate(LoginRequest(email=email, password=password))


def test_token_service_returns_the_token_subject_as_a_user_id() -> None:
    token_service = TokenService(TEST_SECRET_KEY, access_token_expire_minutes=30)

    token = token_service.create_access_token(user_id=7)

    assert token_service.decode_access_token(token) == 7


def test_token_service_rejects_an_expired_token() -> None:
    token_service = TokenService(TEST_SECRET_KEY, access_token_expire_minutes=30)
    expired_token = token_service.create_access_token(
        user_id=7,
        expires_delta=timedelta(seconds=-1),
    )

    with pytest.raises(InvalidAccessTokenError):
        token_service.decode_access_token(expired_token)
