import logging
from collections import Counter

from src.bookworm.cache import cache_result
from src.bookworm.preprocessor import get_clean_tokens

logger = logging.getLogger(__name__)


# Public Functions ------------------------------------------------------------


# NOTE: Takes a book ID, fetches and preprocesses the book to get tokens
@cache_result("lexdiv")
def compute_lexdiv(book_id: int) -> dict[str, float]:
    """
    Returns  lexical diversity metrics as a dict with:
    - tok : total number of word tokens
    - typ : number of unique word tokens
    - hap : number of word tokens occurring only once
    - ttr : number of unique word tokens divided by number of word tokens
    - mwl : mean number of characters per word token
    - mwf : number of word tokens divided by number of unique word tokens
    """
    if not book_id:
        logger.error("lex_div() called with empty book ID")
        raise ValueError("Book ID is empty")

    logger.info(f"Computing lexical diversity for book {book_id}")
    tokens = _fetch_tokens(book_id)

    if not tokens:
        logger.error(f"No tokens found for book {book_id}")
        raise ValueError(f"No tokens found for book {book_id}")

    return compute_lexdiv_from_tokens(tokens)


# NOTE: Takes a list of tokens directly
def compute_lexdiv_from_tokens(tokens: list[str]) -> dict[str, float]:
    """
    Returns  lexical diversity metrics as a dict with:
    - tok : total number of word tokens
    - typ : number of unique word tokens
    - hap : number of word tokens occurring only once
    - ttr : number of unique word tokens divided by number of word tokens
    - mwl : mean number of characters per word token
    - mwf : number of word tokens divided by number of unique word tokens
    """
    if not tokens:
        logger.error("lex_div() called with empty token list")
        raise ValueError("Token list is empty")

    logger.info(f"Computing lexical diversity for {len(tokens)} tokens")

    freq = Counter(tokens)

    tok = len(tokens)  # total number of word tokens
    typ = len(freq)  # number of unique word tokens
    hap = sum(
        1 for count in freq.values() if count == 1
    )  # number of word tokens occurring only once
    ttr = typ / tok  # number of unique words tokens divided by number of word tokens
    mwl = (
        sum(len(token) for token in tokens) / tok
    )  # mean number of characters per word token
    mwf = tok / typ  # number of word token divided by number of unique word tokens

    logger.info("Lexical diversity computation complete.")
    return {
        "tok": tok,
        "typ": typ,
        "hap": hap,
        "ttr": round(ttr, 4),
        "mwl": round(mwl, 4),
        "mwf": round(mwf, 4),
    }


# Private Functions ------------------------------------------------------------


def _fetch_tokens(book_id: int) -> list[str]:
    """Fetches and preprocesses a book by ID, returns normalized tokens without lemmatization or stopword removal."""
    return get_clean_tokens(book_id)
