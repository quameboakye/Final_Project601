import asyncio
from unittest.mock import AsyncMock, MagicMock, patch

from app.auth.redis import get_redis, add_to_blacklist, is_blacklisted


def test_get_redis_creates_connection():
    fake_redis = MagicMock()

    if hasattr(get_redis, "redis"):
        delattr(get_redis, "redis")

    with patch(
        "app.auth.redis.aioredis.from_url",
        new_callable=AsyncMock,
        return_value=fake_redis
    ) as mock_from_url:
        result = asyncio.run(get_redis())

        assert result is fake_redis
        mock_from_url.assert_awaited_once()

    if hasattr(get_redis, "redis"):
        delattr(get_redis, "redis")


def test_get_redis_reuses_connection():
    fake_redis = MagicMock()
    get_redis.redis = fake_redis

    with patch("app.auth.redis.aioredis.from_url", new_callable=AsyncMock) as mock_from_url:
        result = asyncio.run(get_redis())

    assert result is fake_redis
    mock_from_url.assert_not_awaited()
    delattr(get_redis, "redis")


def test_add_to_blacklist():
    fake_redis = MagicMock()
    fake_redis.set = AsyncMock()

    with patch("app.auth.redis.get_redis", new_callable=AsyncMock, return_value=fake_redis):
        asyncio.run(add_to_blacklist("test-jti", 3600))

    fake_redis.set.assert_awaited_once_with("blacklist:test-jti", "1", ex=3600)


def test_is_blacklisted_true():
    fake_redis = MagicMock()
    fake_redis.exists = AsyncMock(return_value=1)

    with patch("app.auth.redis.get_redis", new_callable=AsyncMock, return_value=fake_redis):
        result = asyncio.run(is_blacklisted("test-jti"))

    assert result == 1
    fake_redis.exists.assert_awaited_once_with("blacklist:test-jti")


def test_is_blacklisted_false():
    fake_redis = MagicMock()
    fake_redis.exists = AsyncMock(return_value=0)

    with patch("app.auth.redis.get_redis", new_callable=AsyncMock, return_value=fake_redis):
        result = asyncio.run(is_blacklisted("test-jti"))

    assert result == 0
    fake_redis.exists.assert_awaited_once_with("blacklist:test-jti")
