# "poetry run pytest tests/test_summarizer.py -v" to run this test

import pytest
from src.bookworm.nlp.summarizer import compute_summarize_from_text

FALSE_TEXT = (
    "Alice was beginning to get very tired of sitting by her sister on the bank. "
    "She had nothing to do and was considering whether the pleasure of making a daisy-chain "
    "would be worth the trouble of getting up and picking the daisies. "
    "Suddenly a White Rabbit with pink eyes ran close by her. "
    "The rabbit took a watch out of its waistcoat-pocket and looked at it. "
    "Alice started to her feet and ran across the field after the rabbit. "
    "She was just in time to see it pop down a large rabbit-hole under the hedge. "
    "In another moment down went Alice after it, never once considering how she would get out again. "
    "The rabbit-hole went straight on like a tunnel for some way, and then dipped suddenly down. "
    "Alice found herself falling down what seemed to be a very deep well. "
)

FALSE_TEXT_SHORT = "Alice was tired. She saw a rabbit. The rabbit ran away."


def test_type():
    result = compute_summarize_from_text(FALSE_TEXT)
    assert isinstance(result, str)


def test_output_not_empty():
    result = compute_summarize_from_text(FALSE_TEXT)
    assert len(result) > 0


def test_n_sentences():
    result = compute_summarize_from_text(FALSE_TEXT, n_sentences=2)
    assert isinstance(result, str)
    assert len(result) > 0


def test_short_text():
    result = compute_summarize_from_text(FALSE_TEXT_SHORT, n_sentences=2)
    assert isinstance(result, str)
    assert len(result) > 0


def test_empty_raises():
    with pytest.raises(ValueError):
        compute_summarize_from_text("")


def test_single_sentence():
    result = compute_summarize_from_text(
        "Alice was tired of sitting by her sister on the bank."
    )
    assert isinstance(result, str)
