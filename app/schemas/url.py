# app/schemas/url.py
from pydantic import BaseModel
from datetime import datetime


class URLCreate(BaseModel):
    original_url: str
    
    
class URLResponse(BaseModel):
    id:int
    short_code: str
    original_url: str
    created_at: datetime
    click_count: int
    
    
    model_config = {
        "from_attributes": True  # <-- tells Pydantic to accept ORM objects
    }
