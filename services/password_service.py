from pwdlib import PasswordHash


class PasswordService:
    """Hash and verify passwords without exposing the chosen algorithm to callers."""

    def __init__(self):
        self._password_hash = PasswordHash.recommended()
        self._dummy_hash = self._password_hash.hash("agenith-invalid-credentials")

    def hash(self, password: str) -> str:
        return self._password_hash.hash(password)

    def verify(self, password: str, password_hash: str) -> bool:
        return self._password_hash.verify(password, password_hash)

    def verify_against_dummy_hash(self, password: str) -> None:
        """Spend equivalent work for unknown users to reduce timing leakage."""
        self._password_hash.verify(password, self._dummy_hash)
