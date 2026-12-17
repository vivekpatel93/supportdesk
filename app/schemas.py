from datetime import datetime

from pydantic import BaseModel, Field


class TicketCreate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    description: str = Field(min_length=3)
    priority: str = "medium"

class TicketOut(BaseModel):
    id: int
    title: str
    description: str
    priority: str
    status: str="open"
    created_at : datetime

