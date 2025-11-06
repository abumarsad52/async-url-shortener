# app/api/routes/shortener.py
from fastapi import APIRouter, Depends, HTTPException
from app.db.session import get_db
from app.schemas.url import URLCreate, URLResponse
from app.services.shortcode import generate_short_code
from app.services.cache import get_cached_url, cache_url
from app.crud.url import create_url, get_url_by_code
from app.tasks.analytics import increment_click_count
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi.responses import RedirectResponse
import logging

logger = logging.getLogger(__name__)

router = APIRouter()

@router.post("/shorten", response_model=URLResponse)
async def shorten_url(data: URLCreate, db: AsyncSession = Depends(get_db)):
    try:
        short_code = generate_short_code()
        new_url = await create_url(db, data.original_url, short_code)
        await cache_url(short_code, data.original_url)
        return new_url
    except Exception as e:
        logger.error(f"Error shortening URL: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

@router.get("/r/{short_code}")
async def redirect_to_url(short_code: str, db: AsyncSession = Depends(get_db)):
    try:
        cached_url = await get_cached_url(short_code)
        if cached_url:
            return RedirectResponse(url=cached_url)
        
        db_url = await get_url_by_code(db, short_code)
        if not db_url:
            raise HTTPException(status_code=404, detail="URL not found")

        await cache_url(short_code, db_url.original_url)
        
        # Try to increment click count, but don't fail if Celery is unavailable
        try:
            increment_click_count.delay(db_url.id)
        except Exception as e:
            logger.warning(f"Failed to queue click count update: {e}")
            # Continue anyway - analytics is optional
        
        return RedirectResponse(url=db_url.original_url)
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error redirecting to URL: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

