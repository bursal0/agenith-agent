from datetime import UTC, datetime, timedelta

import jwt
from jwt.exceptions import InvalidTokenError

from core.exceptions import InvalidAccessTokenError


class TokenService:
    """Create and validate short-lived signed access tokens."""

    _algorithm = "HS256"

    def __init__(self, secret_key: str, access_token_expire_minutes: int):
        if len(secret_key.encode("utf-8")) < 32:
            raise ValueError("secret_key must be at least 32 bytes long.")
        if access_token_expire_minutes <= 0:
            raise ValueError("access_token_expire_minutes must be greater than zero.")

        self._secret_key = secret_key
        self._access_token_expire_minutes = access_token_expire_minutes

    def create_access_token(
        self,
        user_id: int,
        expires_delta: timedelta | None = None,
    ) -> str:
        if user_id <= 0:
            raise ValueError("user_id must be greater than zero.")

        expiration = datetime.now(UTC) + (
            expires_delta
            if expires_delta is not None
            else timedelta(minutes=self._access_token_expire_minutes)
        )
        payload = {"sub": str(user_id), "exp": expiration}
        return jwt.encode(payload, self._secret_key, algorithm=self._algorithm)

    def decode_access_token(self, token: str) -> int:
        try:
            payload = jwt.decode(
                token,
                self._secret_key,
                algorithms=[self._algorithm],
            )
            user_id = int(payload["sub"])
        except (InvalidTokenError, KeyError, TypeError, ValueError) as error:
            raise InvalidAccessTokenError("Access token is invalid or expired.") from error

        if user_id <= 0:
            raise InvalidAccessTokenError("Access token is invalid or expired.")

        return user_id
