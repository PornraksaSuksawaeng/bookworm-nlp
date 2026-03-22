# "poetry run pytest tests/test_lexdiv.py -v" to run these tests

import pytest
from src.bookworm.nlp.lexdiv import compute_lexdiv_from_tokens

FALSE_TOKENS = [
    "alice",
    "was",
    "beginning",
    "to",
    "get",
    "very",
    "tired",
    "of",
    "sitting",
    "by",
    "her",
    "sister",
    "on",
    "the",
    "bank",
    "and",
    "of",
    "having",
    "nothing",
    "to",
    "do",
    "once",
    "or",
    "twice",
    "she",
    "had",
    "peeped",
    "into",
    "the",
    "book",
    "her",
    "sister",
    "was",
    "reading",
    "but",
    "it",
    "had",
    "no",
    "pictures",
    "alice",
    "thought",
    "and",
    "what",
    "is",
    "the",
    "use",
    "of",
    "a",
    "book",
]
FALSE_TOKENS2 = [
    "la",
    "la",
    "la",
    "la",
    "la",
    "la",
    "la",
    "la",
    "la",
    "la",
]


def test_keys():
    result = compute_lexdiv_from_tokens(FALSE_TOKENS)
    assert set(result.keys()) == {"tok", "typ", "hap", "ttr", "mwl", "mwf"}


def test_types():
    result = compute_lexdiv_from_tokens(FALSE_TOKENS)
    assert isinstance(result["tok"], int)
    assert isinstance(result["typ"], int)
    assert isinstance(result["hap"], int)
    assert isinstance(result["ttr"], float)
    assert isinstance(result["mwl"], float)
    assert isinstance(result["mwf"], float)


def test_low_div():
    result = compute_lexdiv_from_tokens(FALSE_TOKENS2)
    assert result["tok"] == 10
    assert result["typ"] == 1
    assert result["ttr"] == 0.1
    assert result["hap"] == 0


def test_empty_raises():
    with pytest.raises(ValueError):
        compute_lexdiv_from_tokens([])


def test_single_token():
    result = compute_lexdiv_from_tokens(["alice"])
    assert isinstance(result, dict)
    assert result["tok"] == 1
    assert result["typ"] == 1
    assert result["ttr"] == 1.0
    assert result["hap"] == 1
    assert result["mwf"] == 1.0
