# Router for book-related endpoints.
# Exposes endpoints to fetch book metadata (title, author, bookshelves,...)
# from Gutenberg via fetch_book_metadata().
# GET /books/{book_id}

from fastapi import APIRouter

from src.bookworm.fetcher import fetch_book_metadata, fetch_book_text

router = APIRouter()


@router.get("/{book_id}")
def get_book(book_id: int):
    return fetch_book_metadata(book_id)


@router.get("/{book_id}/text")
def get_book_text(book_id: int):
    return fetch_book_text(book_id)


# TODO: add endpoint to list all available books with metadata
