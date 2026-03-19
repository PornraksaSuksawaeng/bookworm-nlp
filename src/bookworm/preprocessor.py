import logging

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

from src.bookworm.cache import cache_result
from src.bookworm.fetcher import fetch_book_text

logger = logging.getLogger(__name__)

# Constants ----------------------------------------------------------------
# NOTE: Loaded once at module level - not inside the function - to avoid repeated loading on every call.
STOPWORDS = set(stopwords.words("english"))
MIN_LEN_TOKEN = 3
lemmatizer = WordNetLemmatizer()

# Public Functions ------------------------------------------------------------


@cache_result("preprocessed")
def get_clean_tokens(book_id: int) -> list[str]:
    """
    Returns clean tokens for a book by ID.
    Fetches the book text, and preprocesses it.
    Call after first call - all NLP modules use this function.

    Called by: lexdiv.py, topics.py, similarity.py, summarization.py
    """
    logger.info(f"Preprocessing book {book_id}...")
    text = fetch_book_text(book_id)
    return preprocess(text)


def preprocess(text: str) -> list[str]:
    """
    Full preprocessing pipeline on raw text.
    Return a list of clean tokens.

    Steps:
    1. Tokenize text into words using NLTK's word_tokenize.
    2. Convert tokens to lowercase and filter out non-alphabetic tokens.
    3. Remove stopwords and lemmatize remaining tokens.
    4. Filter out tokens shorter than MIN_LEN_TOKEN characters.
    """
    if not text or not text.strip():
        logger.warning("Empty or whitespace-only text provided to preprocess.")
        return []

    tokens = word_tokenize(text)
    tokens = [token.lower() for token in tokens if token.isalpha()]
    tokens = [lemmatizer.lemmatize(token) for token in tokens if token not in STOPWORDS]
    tokens = [token for token in tokens if len(token) >= MIN_LEN_TOKEN]

    logger.info(f"Preprocessing complete. {len(tokens)} clean tokens obtained.")
    return tokens


# # Mock test to verify the preprocessing pipeline works as expected.

# if __name__ == "__main__":
#     logging.basicConfig(level=logging.INFO)
#     book_id = 11  # Alice's Adventures in Wonderland
#     clean_tokens = get_clean_tokens(book_id)
#     print(f"First 20 clean tokens for book {book_id}: {clean_tokens[:20]}")
