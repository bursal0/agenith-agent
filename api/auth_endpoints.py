from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Response, status

from api.auth_dependencies import AuthDependencies
from core.exceptions import EmailAlreadyRegisteredError, InvalidCredentialsError
from database.models import User
from database.session import SessionFactory
from models.auth_schemas import LoginRequest, RegisterRequest, UserResponse
from repositories.user_repository import UserRepository
from services.auth_service import AuthService
from services.password_service import PasswordService
from services.token_service import TokenService


def create_auth_router(
    session_factory: SessionFactory,
    password_service: PasswordService,
    token_service: TokenService,
    cookie_name: str,
    cookie_secure: bool,
    access_token_expire_minutes: int,
) -> APIRouter:
    router = APIRouter(prefix="/auth", tags=["auth"])
    dependencies = AuthDependencies(
        session_factory=session_factory,
        token_service=token_service,
        cookie_name=cookie_name,
    )

    def set_auth_cookie(response: Response, user_id: int) -> None:
        response.set_cookie(
            key=cookie_name,
            value=token_service.create_access_token(user_id),
            max_age=access_token_expire_minutes * 60,
            httponly=True,
            secure=cookie_secure,
            samesite="lax",
            path="/",
        )

    @router.post(
        "/register",
        response_model=UserResponse,
        status_code=status.HTTP_201_CREATED,
    )
    def register(request: RegisterRequest, response: Response) -> User:
        with session_factory() as session:
            auth_service = AuthService(
                session=session,
                user_repository=UserRepository(session),
                password_service=password_service,
            )
            try:
                user = auth_service.register(request)
            except EmailAlreadyRegisteredError as error:
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail="An account already uses this email.",
                ) from error

        set_auth_cookie(response, user.id)
        return user

    @router.post("/login", response_model=UserResponse)
    def login(request: LoginRequest, response: Response) -> User:
        with session_factory() as session:
            auth_service = AuthService(
                session=session,
                user_repository=UserRepository(session),
                password_service=password_service,
            )
            try:
                user = auth_service.authenticate(request)
            except InvalidCredentialsError as error:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Email or password is incorrect.",
                ) from error

        set_auth_cookie(response, user.id)
        return user

    @router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
    def logout(response: Response) -> None:
        response.delete_cookie(
            key=cookie_name,
            httponly=True,
            secure=cookie_secure,
            samesite="lax",
            path="/",
        )

    @router.get("/me", response_model=UserResponse)
    def me(
        current_user: Annotated[
            User,
            Depends(dependencies.get_current_user),
        ],
    ) -> User:
        return current_user

    return router
