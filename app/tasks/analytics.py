# app/tasks/analytics.py
from celery import Celery
from app.core.config import settings
from app.models.url import URL
from app.db.session import AsyncSessionLocal

celery_app = Celery(
    "analytics",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL
)

@celery_app.task
def increment_click_count(url_id: int):
    import asyncio

    async def _increment():
        async with AsyncSessionLocal() as session:
            url = await session.get(URL, url_id)
            if url:
                url.click_count += 1
                await session.commit()
    asyncio.run(_increment())
