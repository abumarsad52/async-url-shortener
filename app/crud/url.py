# app/crud/url.py
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models.url import URL

async def create_url(db:AsyncSession,original_url:str,short_code:str)->URL:
    new_url = URL(original_url=original_url,short_code = short_code )
    db.add(new_url)
    await db.commit()
    await db.refresh(new_url)
    return new_url

async def get_url_by_code(db:AsyncSession, short_code:str):
    result = await db.execute(select(URL).where(URL.short_code == short_code))
    return result.scalars().first()