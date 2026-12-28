import jwt
from fastapi import HTTPException, status

from app.core.security import (
    create_access_token,
    create_refresh_token,
    decode_token,
    verify_password,
)
from app.repositories.revoked_token_repo import RevokedTokenRepository
from app.repositories.user_repo import UserRepository
from app.schemas.auth import TokenResponse


def _unauthorized(detail: str) -> HTTPException:
    return HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail=detail,
        headers={"WWW-Authenticate": "Bearer"},
    )


class AuthService:
    def __init__(self, users: UserRepository, revoked_tokens: RevokedTokenRepository):
        self.users = users
        self.revoked_tokens = revoked_tokens

    def login(self, email: str, password: str) -> TokenResponse:
        user = self.users.get_by_email(email)
        if user is None or not verify_password(password, user.password_hash):
            raise _unauthorized("Incorrect email or password")
        return self._create_token_pair(user.id)

    def refresh(self, refresh_token: str) -> TokenResponse:
        payload = self._check_refresh_token(refresh_token)
        user = self.users.get_by_id(int(payload["sub"]))
        if user is None or not user.is_active:
            raise _unauthorized("User not found or inactive")
        return self._create_token_pair(user.id)

    def logout(self, refresh_token: str) -> None:
        payload = self._check_refresh_token(refresh_token)
        self.revoked_tokens.add(payload["jti"])

    def _check_refresh_token(self, token: str) -> dict:
        try:
            payload = decode_token(token)
        except jwt.ExpiredSignatureError:
            raise _unauthorized("Token has expired")
        except jwt.InvalidTokenError:
            raise _unauthorized("Invalid token")

        if payload["type"] != "refresh" or "jti" not in payload:
            raise _unauthorized("Invalid token type")

        if self.revoked_tokens.is_revoked(payload["jti"]):
            raise _unauthorized("Token has been revoked")

        return payload

    def _create_token_pair(self, user_id: int) -> TokenResponse:
        return TokenResponse(
            access_token=create_access_token(user_id),
            refresh_token=create_refresh_token(user_id),
        )