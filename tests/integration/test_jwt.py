import asyncio
from datetime import timedelta
from unittest.mock import AsyncMock, MagicMock, patch
from uuid import uuid4

import pytest
from fastapi import HTTPException, status
from jose import JWTError, jwt

from app.auth.jwt import (
    create_token,
    decode_token,
    get_current_user,
    get_password_hash,
    verify_password
)
from app.schemas.token import TokenType


def test_password_helpers():
    hashed = get_password_hash("SecurePass123!")

    assert verify_password("SecurePass123!", hashed) is True
    assert verify_password("WrongPass123!", hashed) is False


def test_create_access_token_with_uuid():
    user_id = uuid4()
    token = create_token(user_id, TokenType.ACCESS)

    payload = jwt.decode(
        token,
        __import__("app.auth.jwt", fromlist=["settings"]).settings.JWT_SECRET_KEY,
        algorithms=["HS256"]
    )

    assert payload["sub"] == str(user_id)
    assert payload["type"] == "access"
    assert payload["jti"]


def test_create_refresh_token():
    token = create_token("user-123", TokenType.REFRESH)

    assert isinstance(token, str)
    assert token


def test_create_token_with_custom_expiration():
    token = create_token(
        "user-123",
        TokenType.ACCESS,
        expires_delta=timedelta(minutes=5)
    )

    assert isinstance(token, str)


def test_create_token_encoding_failure():
    with patch("app.auth.jwt.jwt.encode", side_effect=Exception("encoding failed")):
        with pytest.raises(HTTPException) as exc_info:
            create_token("user-123", TokenType.ACCESS)

    assert exc_info.value.status_code == status.HTTP_500_INTERNAL_SERVER_ERROR
    assert "Could not create token" in exc_info.value.detail


def test_decode_access_token():
    token = create_token("user-123", TokenType.ACCESS)

    with patch("app.auth.jwt.is_blacklisted", new_callable=AsyncMock, return_value=False):
        payload = asyncio.run(decode_token(token, TokenType.ACCESS))

    assert payload["sub"] == "user-123"


def test_decode_token_wrong_type():
    with patch(
        "app.auth.jwt.jwt.decode",
        return_value={"type": "refresh", "jti": "test-jti"}
    ):
        with pytest.raises(HTTPException) as exc_info:
            asyncio.run(decode_token("test-token", TokenType.ACCESS))

    assert exc_info.value.status_code == status.HTTP_401_UNAUTHORIZED
    assert exc_info.value.detail == "Invalid token type"


def test_decode_blacklisted_token():
    token = create_token("user-123", TokenType.ACCESS)

    with patch("app.auth.jwt.is_blacklisted", new_callable=AsyncMock, return_value=True):
        with pytest.raises(HTTPException) as exc_info:
            asyncio.run(decode_token(token, TokenType.ACCESS))

    assert exc_info.value.detail == "Token has been revoked"


def test_decode_expired_token():
    with patch("app.auth.jwt.jwt.decode", side_effect=jwt.ExpiredSignatureError()):
        with pytest.raises(HTTPException) as exc_info:
            asyncio.run(decode_token("expired", TokenType.ACCESS))

    assert exc_info.value.detail == "Token has expired"


def test_decode_invalid_token():
    with patch("app.auth.jwt.jwt.decode", side_effect=JWTError("invalid")):
        with pytest.raises(HTTPException) as exc_info:
            asyncio.run(decode_token("invalid", TokenType.ACCESS))

    assert exc_info.value.detail == "Could not validate credentials"


def test_get_current_user_success(test_user):
    db = MagicMock()
    db.query.return_value.filter.return_value.first.return_value = test_user

    with patch(
        "app.auth.jwt.decode_token",
        new_callable=AsyncMock,
        return_value={"sub": str(test_user.id)}
    ):
        result = asyncio.run(get_current_user(token="valid", db=db))

    assert result is test_user


def test_get_current_user_not_found():
    db = MagicMock()
    db.query.return_value.filter.return_value.first.return_value = None

    with patch(
        "app.auth.jwt.decode_token",
        new_callable=AsyncMock,
        return_value={"sub": str(uuid4())}
    ):
        with pytest.raises(HTTPException) as exc_info:
            asyncio.run(get_current_user(token="valid", db=db))

    assert exc_info.value.status_code == status.HTTP_401_UNAUTHORIZED
    assert "User not found" in exc_info.value.detail


def test_get_current_user_inactive(test_user):
    test_user.is_active = False
    db = MagicMock()
    db.query.return_value.filter.return_value.first.return_value = test_user

    with patch(
        "app.auth.jwt.decode_token",
        new_callable=AsyncMock,
        return_value={"sub": str(test_user.id)}
    ):
        with pytest.raises(HTTPException) as exc_info:
            asyncio.run(get_current_user(token="valid", db=db))

    assert exc_info.value.status_code == status.HTTP_401_UNAUTHORIZED
    assert "Inactive user" in exc_info.value.detail
