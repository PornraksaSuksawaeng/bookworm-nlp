from fastapi import APIRouter
import logging

from api.utils import handle_error

from src.bookworm.fetcher import fetch_book_metadata, fetch_book_text

logger = logging.getLogger(__name__)

router = APIRouter()


@router.get("/{book_id}")
def get_book(book_id: int):
    return handle_error(fetch_book_metadata, book_id)


@router.get("/{book_id}/text")
def get_book_text(book_id: int):
    return {"text": handle_error(fetch_book_text, book_id)}


# TODO: add endpoint to list all available books with metadata
