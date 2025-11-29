# schemas.py
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class TransactionCreate(BaseModel):
    title: str
    amount: float
    type: str
    category: Optional[str] = None
    source: Optional[str] = None

class TransactionRead(TransactionCreate):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True
