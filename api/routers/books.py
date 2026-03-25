from fastapi import APIRouter, HTTPException
from typing import Callable
import logging

from src.bookworm.fetcher import fetch_book_metadata, fetch_book_text

logger = logging.getLogger(__name__)

router = APIRouter()


@router.get("/{book_id}")
def get_book(book_id: int):
    return _handle_error(fetch_book_metadata, book_id)


@router.get("/{book_id}/text")
def get_book_text(book_id: int):
    return {"text": _handle_error(fetch_book_text, book_id)}


# TODO: add endpoint to list all available books with metadata


def _handle_error(func: Callable, *args):
    try:
        return func(*args)
    except ValueError as e:
        logger.warning(f"ValueError: {e}")
        raise HTTPException(status_code=404, detail=str(e))
    except ConnectionError as e:
        logger.error(f"ConnectionError: {e}")
        raise HTTPException(
            status_code=503,
            detail="Cannot reach Gutenberg. Check your internet connection.",
        )
    except TimeoutError as e:
        logger.error(f"TimeoutError: {e}")
        raise HTTPException(
            status_code=504, detail="Gutenberg timed out. Try again later."
        )
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        raise HTTPException(status_code=500, detail="Internal server error.")
