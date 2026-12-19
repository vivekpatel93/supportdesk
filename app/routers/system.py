from fastapi import APIRouter

from app.config import APP_VERSION
from app.utils import clamp, format_greeting

router = APIRouter(tags=["system"])


@router.get("/health")
def health():
    return {"status": "ok"}


@router.get("/version")
def version():
    return {"app": "SupportDesk", "version": APP_VERSION}


@router.get("/hello/{name}")
def hello(name: str, greeting: str = "Hello"):
    return {"message": format_greeting(name, greeting)}


@router.get("/page-size")
def page_size(size: int = 10):
    return {"requested": size, "used": clamp(size, 1, 100)}