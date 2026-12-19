from datetime import UTC, datetime

from fastapi import APIRouter, HTTPException

from app.enums import TicketStatus
from app.schemas.ticket import TicketCreate, TicketOut

router = APIRouter(tags=["tickets"])

tickets_db: list[TicketOut] = []


@router.post("/tickets", response_model=TicketOut, status_code=201)
def create_ticket(payload: TicketCreate):
    ticket = TicketOut(
        id=len(tickets_db) + 1,
        title=payload.title,
        description=payload.description,
        priority=payload.priority,
        created_at=datetime.now(UTC),
    )
    tickets_db.append(ticket)
    return ticket


@router.get("/tickets", response_model=list[TicketOut])
def list_tickets(status: TicketStatus | None = None):
    if status is None:
        return tickets_db

    result = []
    for ticket in tickets_db:
        if ticket.status == status:
            result.append(ticket)
    return result


@router.get("/tickets/{ticket_id}", response_model=TicketOut)
def get_ticket(ticket_id: int):
    for ticket in tickets_db:
        if ticket.id == ticket_id:
            return ticket
    raise HTTPException(status_code=404, detail="Ticket not found")
