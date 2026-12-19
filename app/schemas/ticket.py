from datetime import datetime

from pydantic import BaseModel, Field

from app.enums import Priority, TicketStatus


class TicketCreate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    description: str = Field(min_length=5)
    priority: Priority = Priority.MEDIUM


class TicketOut(BaseModel):
    id: int
    title: str
    description: str
    priority: Priority
    status: TicketStatus = TicketStatus.OPEN
    created_at: datetime