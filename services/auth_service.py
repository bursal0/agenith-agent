from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from core.exceptions import EmailAlreadyRegisteredError, InvalidCredentialsError
from database.models import User
from models.auth_schemas import LoginRequest, RegisterRequest
from repositories.user_repository import UserRepository
from services.password_service import PasswordService


class AuthService:
    """Business rules for registering and authenticating Agenith users."""

    def __init__(
        self,
        session: Session,
        user_repository: UserRepository,
        password_service: PasswordService,
    ):
        self._session = session
        self._user_repository = user_repository
        self._password_service = password_service

    def register(self, request: RegisterRequest) -> User:
        if self._user_repository.get_by_email(request.email) is not None:
            raise EmailAlreadyRegisteredError("An account already uses this email.")

        try:
            user = self._user_repository.create(
                email=request.email,
                password_hash=self._password_service.hash(request.password),
            )
            self._session.commit()
        except IntegrityError as error:
            self._session.rollback()
            raise EmailAlreadyRegisteredError(
                "An account already uses this email."
            ) from error
        except Exception:
            self._session.rollback()
            raise

        return user

    def authenticate(self, request: LoginRequest) -> User:
        user = self._user_repository.get_by_email(request.email)

        if user is None:
            self._password_service.verify_against_dummy_hash(request.password)
            raise InvalidCredentialsError("Email or password is incorrect.")

        if not self._password_service.verify(
            request.password,
            user.password_hash,
        ):
            raise InvalidCredentialsError("Email or password is incorrect.")

        return user
