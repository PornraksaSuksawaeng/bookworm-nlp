# NOTE: logging is used instead of print because in production and Docker, logs are captured by Cloudwatch.
import logging
import os
from pathlib import Path

import requests

logger = logging.getLogger(__name__)

# Constants ----------------------------------------------------------------
GUTENBERG_BASE_URL = "https://www.gutenberg.org/files"
GUTENDEX_BASE_URL = "https://gutendex.com/books"
# NOTE: In Docker we can set the BOOKWORM_DATA_DIR=/app/data and the whole pipeline adapts automatically.
DATA_DIR = Path(os.getenv("BOOKWORM_DATA_DIR", "data"))
BOOKS_DIR = DATA_DIR / "books"
REQUEST_TIMEOUT = 10

# Public Functions ------------------------------------------------------------


def fetch_book_text(book_id: int) -> str:
    """
    Returns the clean text of a book by ID.
    Reads from disk if already downloaded, otherwise fetches from Gutenberg.
    """
    if _is_on_disk(book_id):
        logger.info(f"Book {book_id} found on disk. Reading...")
        return _read_from_disk(book_id)
    logger.info(f"Book {book_id} not found on disk. Downloading from Gutenberg...")
    raw_text = _download_raw_text(book_id)
    clean_text = _clean_gutenberg_text(raw_text)
    _save_to_disk(book_id, clean_text)
    return clean_text


def fetch_book_metadata(book_id: int) -> dict:
    url = f"{GUTENDEX_BASE_URL}/{book_id}"
    try:
        response = requests.get(url, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
    except requests.exceptions.ConnectionError:
        raise ConnectionError("Cannot reach Gutendex. Check your internet connection.")
    except requests.exceptions.Timeout:
        raise TimeoutError(f"Gutendex timed out for book {book_id}.")
    except requests.exceptions.HTTPError:
        raise ValueError(f"Book {book_id} not found on Gutendex.")

    data = response.json()
    authors = ", ".join([a["name"] for a in data.get("authors", [])])
    bookshelves = ", ".join(data.get("bookshelves", []))
    return {
        "id": str(book_id),
        "title": data.get("title", "Unknown"),
        "authors": authors or "Unknown",
        "bookshelves": bookshelves or "Unknown",
    }


def fetch_all_books(book_ids: list[int]) -> list[dict]:
    """
    Pre-downloads all books in the given list.
    Used by similarity.py which needs all 21 books on disk
    """
    for book_id in book_ids:
        try:
            fetch_book_text(book_id)
            logger.info(f"Successfully fetched book {book_id}")
        except Exception as e:
            logger.error(f"Error fetching book {book_id}: {e}")


# Private Helper Functions ---------------------------------------------------
def _is_on_disk(book_id: int) -> bool:
    """Returns True if the book text file exists on disk, False otherwise."""
    return (_book_path(book_id)).exists()


def _read_from_disk(book_id: int) -> str:
    """Reads the book text from disk and returns it as a string."""
    return (_book_path(book_id)).read_text(encoding="utf-8")


def _book_path(book_id: int) -> Path:
    """Returns the file path for a given book ID."""
    return BOOKS_DIR / f"{book_id}.txt"


def _download_raw_text(book_id: int) -> str:
    # NOTE: Gutenberg has multiple URL patterns for the same book, so we try them in order until one works.
    urls = [
        f"{GUTENBERG_BASE_URL}/{book_id}/{book_id}-0.txt",
        f"{GUTENBERG_BASE_URL}/{book_id}/{book_id}.txt",
    ]

    for url in urls:
        try:
            logger.info(f"Trying to download book {book_id} from {url}...")
            response = requests.get(url, timeout=REQUEST_TIMEOUT)
            if response.status_code == 200:
                logger.info(f"Successfully downloaded book {book_id} from {url}")
                return response.text
        except requests.exceptions.ConnectionError as e:
            logger.warning(
                f"Connection error while trying to download book {book_id} from {url}: {e}"
            )
        except requests.exceptions.Timeout as e:
            logger.warning(
                f"Timeout while trying to download book {book_id} from {url}: {e}"
            )
    logger.error(f"Failed to download book {book_id} from all known URLs.")
    raise Exception(f"Could not download book {book_id} from Gutenberg.")


def _clean_gutenberg_text(raw_text: str) -> str:
    """
    Strips the Gutenberg header and footer from the raw text.
    Returns only the actual book content.
    """
    # TODO: HANDLE EDGE CASE WITH DIFFERENT MARKERS?
    start_marker = "*** START OF THE PROJECT GUTENBERG EBOOK"
    end_marker = "*** END OF THE PROJECT GUTENBERG EBOOK"

    start_idx = raw_text.find(start_marker)
    end_idx = raw_text.find(end_marker)

    if start_idx == -1 or end_idx == -1:
        logger.warning(
            "Could not find Gutenberg start/end markers. Returning raw text."
        )
        return raw_text

    # skip the start marker line itself
    return raw_text[start_idx + len(start_marker) : end_idx].strip()


def _save_to_disk(book_id: int, text: str):
    """Saves the cleaned book text to disk."""
    BOOKS_DIR.mkdir(parents=True, exist_ok=True)
    _book_path(book_id).write_text(text, encoding="utf-8")
    logger.info(f"Saved cleaned book {book_id} to {_book_path(book_id)}")
