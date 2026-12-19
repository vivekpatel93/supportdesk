from fastapi import FastAPI

from app.config import APP_VERSION
from app.routers import system, tickets

app = FastAPI(title="SupportDesk", version=APP_VERSION)

app.include_router(system.router)
app.include_router(tickets.router)