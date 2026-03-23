import pytest
from unittest.mock import patch
from src.bookworm.card import compute_card

MOCK_INFO = {
    "id": "11",
    "title": "Alice's Adventures in Wonderland",
    "authors": "Lewis Carroll",
    "bookshelves": "Children's Literature",
}
MOCK_LEXDIV = {
    "tok": 27000,
    "typ": 3400,
    "hap": 1800,
    "ttr": 0.155,
    "mwl": 4.8,
    "mwf": 8.01,
}
MOCK_TOPICS = {
    1: ["alice", "rabbit"],
    2: ["queen", "court"],
    3: ["hatter", "tea"],
    4: ["trial", "jury"],
}
MOCK_ENTITIES = {"characters": ["Alice", "White Rabbit"], "locations": ["Wonderland"]}
MOCK_SUMMARY = "Alice falls down a rabbit hole into a fantastical world."
MOCK_SIMILAR = [
    "Through the Looking-Glass",
    "Peter Pan",
    "The Wonderful Wizard of Oz",
    "The Secret Garden",
    "The Jungle Book",
]


# Unit tests ---------------------------------------------------------------------
def test_card_returns_correct_keys():
    with (
        patch("src.bookworm.card.fetch_book_metadata", return_value=MOCK_INFO),
        patch("src.bookworm.card.compute_lexdiv", return_value=MOCK_LEXDIV),
        patch("src.bookworm.card.compute_topics", return_value=MOCK_TOPICS),
        patch("src.bookworm.card.compute_entities", return_value=MOCK_ENTITIES),
        patch("src.bookworm.card.compute_summarize", return_value=MOCK_SUMMARY),
        patch("src.bookworm.card.compute_similar", return_value=MOCK_SIMILAR),
    ):
        result = compute_card.__wrapped__(11)
    assert set(result.keys()) == {
        "info",
        "lexdiv",
        "topics",
        "entities",
        "summary",
        "similar",
    }


def test_card_info_is_correct():
    with (
        patch("src.bookworm.card.fetch_book_metadata", return_value=MOCK_INFO),
        patch("src.bookworm.card.compute_lexdiv", return_value=MOCK_LEXDIV),
        patch("src.bookworm.card.compute_topics", return_value=MOCK_TOPICS),
        patch("src.bookworm.card.compute_entities", return_value=MOCK_ENTITIES),
        patch("src.bookworm.card.compute_summarize", return_value=MOCK_SUMMARY),
        patch("src.bookworm.card.compute_similar", return_value=MOCK_SIMILAR),
    ):
        result = compute_card.__wrapped__(11)
    assert result["info"] == MOCK_INFO


def test_card_lexdiv_is_correct():
    with (
        patch("src.bookworm.card.fetch_book_metadata", return_value=MOCK_INFO),
        patch("src.bookworm.card.compute_lexdiv", return_value=MOCK_LEXDIV),
        patch("src.bookworm.card.compute_topics", return_value=MOCK_TOPICS),
        patch("src.bookworm.card.compute_entities", return_value=MOCK_ENTITIES),
        patch("src.bookworm.card.compute_summarize", return_value=MOCK_SUMMARY),
        patch("src.bookworm.card.compute_similar", return_value=MOCK_SIMILAR),
    ):
        result = compute_card.__wrapped__(11)
    assert result["lexdiv"] == MOCK_LEXDIV


# Integration tests ----------------------------------------------------------------
@pytest.mark.integration
def test_real_card_all_keys_present():
    result = compute_card(11)
    assert set(result.keys()) == {
        "info",
        "lexdiv",
        "topics",
        "entities",
        "summary",
        "similar",
    }


@pytest.mark.integration
def test_real_card_similar_has_five_books():
    result = compute_card(11)
    assert len(result["similar"]) == 5
