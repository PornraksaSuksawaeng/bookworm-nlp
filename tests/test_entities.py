import pytest
from unittest.mock import patch
from src.bookworm.nlp.entities import compute_entities

SAMPLE_TEXT = (
    "Alice and Bob went to the park. Alice loves the park. They live in New York."
    "Alice is a friend of Charlie. Bob works at Acme Corp."
    "The Mad Hatter is a character in Alice's Adventures in Wonderland."
    "Alice's Adventures in Wonderland is a novel by Lewis Carroll."
)


# Unit test -------------------------------------------------------------------
def test_return_correct_keys():
    with patch("src.bookworm.nlp.entities.fetch_book_text", return_value=SAMPLE_TEXT):
        result = compute_entities.__wrapped__(11)
    assert "characters" in result
    assert "locations" in result


def test_characters_is_list():
    with patch("src.bookworm.nlp.entities.fetch_book_text", return_value=SAMPLE_TEXT):
        result = compute_entities.__wrapped__(11)
    assert isinstance(result["characters"], list)


def test_locations_is_list():
    with patch("src.bookworm.nlp.entities.fetch_book_text", return_value=SAMPLE_TEXT):
        result = compute_entities.__wrapped__(11)
    assert isinstance(result["locations"], list)


def test_empty_text_returns_empty_lists():
    with patch("src.bookworm.nlp.entities.fetch_book_text", return_value=""):
        result = compute_entities.__wrapped__(11)
    assert result["characters"] == [] or result == []
    assert result["locations"] == [] if isinstance(result, dict) else True


def test_no_empty_strings_in_results():
    with patch("src.bookworm.nlp.entities.fetch_book_text", return_value=SAMPLE_TEXT):
        result = compute_entities.__wrapped__(11)
    for name in result["characters"]:
        assert len(name.strip()) > 0
    for loc in result["locations"]:
        assert len(loc.strip()) > 0


# Integration test ----------------------------------------------------------------
@pytest.mark.integration
def test_real_book_returns_correct_keys():
    result = compute_entities(11)
    assert "characters" in result
    assert "locations" in result


@pytest.mark.integration
def test_real_book_alice_is_character():
    result = compute_entities(11)
    characters_lower = [c.lower() for c in result["characters"]]
    assert any("alice" in c for c in characters_lower)


@pytest.mark.integration
def test_real_book_locations_not_empty():
    result = compute_entities(11)
    assert len(result["locations"]) > 0
