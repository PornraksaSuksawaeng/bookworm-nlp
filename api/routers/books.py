# Router for book-related endpoints.
# Exposes endpoints to fetch book metadata (title, author, bookshelves,...)
# from Gutenberg via fetch_book_metadata().
# GET /books/{book_id}

from fastapi import APIRouter


router = APIRouter()
