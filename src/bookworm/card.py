import logging

from src.bookworm.fetcher import fetch_book_metadata
from src.bookworm.nlp.lexdiv import compute_lexdiv
from src.bookworm.nlp.topics import compute_topics
from src.bookworm.nlp.entities import compute_entities
from src.bookworm.nlp.summarizer import compute_summarize
from src.bookworm.nlp.similarity import compute_similarity
from src.bookworm.cache import cache_result

logger = logging.getLogger(__name__)


@cache_result("card")
def compute_card(book_id: int) -> dict:
    """
    Aggregates all NLP results into a full book card.
    Each sub-result is independently cached — so subsequent calls are instant.
    Returns the full book card dict as specified by the subject.
    """
    logger.info(f"Computing card for book {book_id}...")

    info = fetch_book_metadata(book_id)
    lexdiv = compute_lexdiv(book_id)
    topics = compute_topics(book_id)
    entities = compute_entities(book_id)
    summary = compute_summarize(book_id)
    similar = compute_similarity(book_id)

    logger.info(f"Card computation complete for book {book_id}.")

    return {
        "info": info,
        "lexdiv": lexdiv,
        "topics": topics,
        "entities": entities,
        "summary": summary,
        "similar": similar,
    }
