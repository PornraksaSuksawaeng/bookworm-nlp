from fastapi import APIRouter
import logging

from api.utils import handle_error

from src.bookworm.fetcher import fetch_book_metadata, fetch_book_text
from src.bookworm.nlp.similarity import BOOKS

logger = logging.getLogger(__name__)

router = APIRouter()


@router.get("/")
def get_books():
    return {"books": [{"id": key, "title": value} for key, value in BOOKS.items()]}


@router.get("/{book_id}")
def get_book(book_id: int):
    return handle_error(fetch_book_metadata, book_id)


@router.get("/{book_id}/text")
def get_book_text(book_id: int):
    return {"text": handle_error(fetch_book_text, book_id)}
