import logging
import os
from pathlib import Path
from functools import wraps

import joblib

logger = logging.getLogger(__name__)

# Constants ----------------------------------------------------------------
# NOTE: In Docker we can set the BOOKWORM_DATA_DIR=/app/data and the whole pipeline adapts automatically.
DATA_DIR = Path(os.getenv("BOOKWORM_DATA_DIR", "data"))
CACHE_DIR = DATA_DIR / "cache"


# Public Functions ------------------------------------------------------------
def cache_result(cache_key: str):
    """
    Decorator factory that caches the result of a function to disk using joblib.
    Usage:
        @cache_result(cache_key="lexdiv")
        def compute_lexdiv(book_id: int) -> dict:
            ...
    The cache is keyed by cache_key + book_id.
    First call computes and saves to disk.
    Subsequent calls: loads from disk instantly if available, otherwise recomputes and saves.
    """

    def decorator(func):
        @wraps(func)
        def wrapper(book_id: int, *args, **kwargs):
            if _cache_exists(cache_key, book_id):
                logger.info(f"Cache hit for {cache_key} and book {book_id}.")
                return _load_cache(cache_key, book_id)
            logger.info(f"Cache miss for {cache_key} and book {book_id}. Computing...")
            result = func(book_id, *args, **kwargs)
            _save_cache(cache_key, book_id, result)
            return result

        return wrapper

    return decorator


# Private Helper Functions ------------------------------------------------------------
def _cache_path(cache_key: str, book_id: int) -> Path:
    """
    Returns the full path to the cache file for the given cache_key and book_id.
    """
    return CACHE_DIR / f"{cache_key}_{book_id}.joblib"


def _cache_exists(cache_key: str, book_id: int) -> bool:
    """
    Returns True if the cache file exists for the given cache_key and book_id, False otherwise.
    """
    return _cache_path(cache_key, book_id).exists()


def _load_cache(cache_key: str, book_id: int):
    """
    Loads and returns the cached object from disk using joblib, or returns None if it fails.
    """
    try:
        return joblib.load(_cache_path(cache_key, book_id))
    except Exception as e:
        logger.warning(f"Failed to load cache for {cache_key} and book {book_id}: {e}")
        return None


def _save_cache(cache_key: str, book_id: int, data):
    """
    Saves the object using joblib serialization
    """
    try:
        CACHE_DIR.mkdir(parents=True, exist_ok=True)
        joblib.dump(data, _cache_path(cache_key, book_id))
        logger.info(f"Saved cache for {cache_key} and book {book_id}")
    except Exception as e:
        logger.warning(f"Failed to save cache for {cache_key} and book {book_id}: {e}")
