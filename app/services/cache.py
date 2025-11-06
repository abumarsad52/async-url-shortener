# app/services/cache.py
from redis import asyncio as aioredis
from redis.exceptions import ConnectionError as RedisConnectionError
import logging

from app.core.config import settings

logger = logging.getLogger(__name__)

# Initialize Redis client lazily
redis = None

def get_redis_client():
    """Get or create Redis client"""
    global redis
    if redis is None:
        try:
            redis = aioredis.from_url(settings.REDIS_URL, decode_responses=True)
        except Exception as e:
            logger.error(f"Failed to create Redis client: {e}")
            redis = None
    return redis

async def get_cached_url(short_code: str):
    """Get cached URL, return None if Redis is unavailable"""
    try:
        client = get_redis_client()
        if client is None:
            return None
        return await client.get(short_code)
    except (RedisConnectionError, Exception) as e:
        logger.warning(f"Redis cache miss or error for {short_code}: {e}")
        return None

async def cache_url(short_code: str, original_code: str):
    """Cache URL, silently fail if Redis is unavailable"""
    try:
        client = get_redis_client()
        if client is None:
            return
        await client.set(short_code, original_code, ex=3600)  # 1 hour expiration
    except (RedisConnectionError, Exception) as e:
        logger.warning(f"Failed to cache URL {short_code}: {e}")
        # Don't raise - caching is optional