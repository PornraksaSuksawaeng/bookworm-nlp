import logging

from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lsa import LsaSummarizer
from sumy.nlp.stemmers import Stemmer
from sumy.utils import get_stop_words

from src.bookworm.cache import cache_result
from src.bookworm.fetcher import fetch_book_text

logger = logging.getLogger(__name__)


@cache_result("summarize")
def compute_summarize(
    book_id: int, n_sentences: int = 3, language: str = "english"
) -> str:
    """
    Returns a summary of a book by ID using LSA extractive summarization.
    Fetches the book text from Gutenberg and selects the most representative sentences.
    """
    if not book_id:
        logger.error("compute_summarize() called with empty book ID")
        raise ValueError("Book ID is empty")

    logger.info(f"Summarizing book {book_id} into {n_sentences} sentences")
    text = fetch_book_text(book_id)

    if not text:
        logger.error(f"No text found for book {book_id}")
        raise ValueError(f"No text found for book {book_id}")

    return compute_summarize_from_text(text, n_sentences, language)


# NOTE: compute_summarize uses raw text (not tokens) because sumy handles its own tokenization internally.
def compute_summarize_from_text(
    text: str, n_sentences: int = 3, language: str = "english"
) -> str:
    """
    Returns a summary from raw text using LSA extractive summarization.
    Selects the most representative sentences from the original text.
    """
    if not text:
        logger.error("compute_summarize_from_text() called with empty text")
        raise ValueError("Text is empty")

    logger.info("Summarizing text into sentences")
    parser = PlaintextParser.from_string(text, Tokenizer(language))
    summarizer = LsaSummarizer(Stemmer(language))
    summarizer.stop_words = get_stop_words(language)
    summary = summarizer(parser.document, n_sentences)
    result = " ".join(str(sentence) for sentence in summary)

    logger.info("Summarization complete.")
    return result
