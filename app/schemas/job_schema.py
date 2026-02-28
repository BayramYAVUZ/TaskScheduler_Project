from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class JobCreate(BaseModel):
    name: str
    description: Optional[str] = None
    priority: int = 2
    max_retries: int = 3
    execute_at: Optional[datetime] = None

class JobResponse(BaseModel):
    id: int
    name: str
    description: Optional[str]
    status: str
    priority: int
    retries: int
    max_retries: int
    execute_at: Optional[datetime]
    created_at: datetime

    class Config:
        from_attributes = True