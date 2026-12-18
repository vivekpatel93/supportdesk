from datetime import UTC, datetime

from fastapi import FastAPI, HTTPException

from app.schemas import TicketCreate, TicketOut
from app.utils import clamp, format_greeting

APP_VERSION = "0.1.0"

app = FastAPI(title="Support Desk", version=APP_VERSION)

@app.get("/health")
def health():
    return {"status":"ok"}

@app.get("/version")
def version():
    return {"app":"Support Desk", "version":APP_VERSION}

@app.get("/hello/{name}")
def hello(name:str,greeting: str="Hello"):
    return {"message": format_greeting(name,greeting)}

@app.get("/page-size")
def page_size(size:int =10):
    return {"requested": size, "used":clamp(size,1,100)}

tickets_db: list[TicketOut] = []

@app.post("/tickets", response_model=TicketOut, status_code=201)
def create_ticket(payload: TicketCreate):
    ticket = TicketOut(
        id = len(tickets_db) + 1,
        **payload.model_dump(),
        created_at=datetime.now(UTC),
    )
    tickets_db.append(ticket)
    return ticket

@app.get("/tickets", response_model=list[TicketOut])
def list_tickets():
    return tickets_db


@app.get("/tickets/{ticket_id}", response_model=TicketOut)
def get_ticket(ticket_id: int):
    for ticket in tickets_db:
        if ticket.id == ticket_id:
            return ticket
    raise HTTPException(status_code=404, detail="Ticket not found")