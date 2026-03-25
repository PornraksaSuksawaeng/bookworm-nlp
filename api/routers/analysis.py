from fastapi import APIRouter
import logging

from api.utils import handle_error

from src.bookworm.nlp.lexdiv import compute_lexdiv
from src.bookworm.nlp.summarizer import compute_summarize
from src.bookworm.nlp.entities import compute_entities
from src.bookworm.nlp.topics import compute_topics
from src.bookworm.nlp.similarity import compute_similarity
from src.bookworm.card import compute_card

logger = logging.getLogger(__name__)

router = APIRouter()


@router.get("/{book_id}/lexdiv")
def get_lexdiv(book_id: int):
    return handle_error(compute_lexdiv, book_id)


@router.get("/{book_id}/summarize")
def get_summarize(book_id: int):
    return {"summary": handle_error(compute_summarize, book_id)}


@router.get("/{book_id}/entities")
def get_entities(book_id: int):
    return handle_error(compute_entities, book_id)


@router.get("/{book_id}/topics")
def get_topics(book_id: int):
    return handle_error(compute_topics, book_id)


@router.get("/{book_id}/similarity")
def get_similar(book_id: int):
    return handle_error(compute_similarity, book_id)


@router.get("/{book_id}/card")
def get_card(book_id: int):
    return handle_error(compute_card, book_id)
