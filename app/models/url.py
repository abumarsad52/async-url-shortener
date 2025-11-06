# app/models/url.py
from datetime import datetime
from typing import Optional
from sqlalchemy import String, Integer, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base

class URL (Base):
    __tablename__ = "urls"
    id: Mapped[int] = mapped_column(Integer,primary_key=True,index=True)
    original_url: Mapped[str]= mapped_column(String(512),nullable=False)
    short_code:Mapped[str]= mapped_column(String(10),unique=True,index=True,nullable=False)
    created_at:Mapped[datetime] = mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    
    click_count:Mapped[int]= mapped_column(Integer,default=0,nullable=False)