from fastapi import HTTPException, Request, status

from core.exceptions import InvalidAccessTokenError
from database.models import User
from database.session import SessionFactory
from repositories.user_repository import UserRepository
from services.token_service import TokenService

class AuthDependencies:
    """Resolve authentication state for protected FastAPI endpoints."""

    def __init__(
        self,
        session_factory: SessionFactory,
        token_service: TokenService,
        cookie_name: str,
    ):
        self._session_factory = session_factory
        self._token_service = token_service
        self._cookie_name = cookie_name

    def get_current_user(self, request: Request) -> User:
        token = request.cookies.get(self._cookie_name)
        if token is None:
            raise self._unauthorized()

        try:
            user_id = self._token_service.decode_access_token(token)
        except InvalidAccessTokenError as error:
            raise self._unauthorized() from error

        with self._session_factory() as session:
            user = UserRepository(session).get_by_id(user_id)

        if user is None:
            raise self._unauthorized()

        return user

    @staticmethod
    def _unauthorized() -> HTTPException:
        return HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication required.",
        )
