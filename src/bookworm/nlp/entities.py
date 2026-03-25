import logging
import re

import spacy

from src.bookworm.fetcher import fetch_book_text
from src.bookworm.cache import cache_result

logger = logging.getLogger(__name__)

# Load spaCy model once at module level to avoid repeated loading on every call.
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    logger.error(
        "SpaCy model 'en_core_web_sm' not found. Please run: python -m spacy download en_core_web_sm"
    )
    raise

FALSE_POSITIVE = {
    "gutenberg",
    "project gutenberg",
    "chapter",
    "section",
    "part",
    "volume",
}


@cache_result("entities")
def compute_entities(book_id: int) -> dict:
    """
    Extracts named entities from a book by ID using spaCy.
    Returns a dictionary with lists of characters and locations.
    """
    logger.info(f"Extracting entities from book {book_id}...")

    text = fetch_book_text(book_id)
    if not text:
        logger.warning(
            f"No text found for book {book_id}. Returning empty entity list."
        )
        return {"characters": [], "locations": []}

    characters = {}
    locations = {}

    chunk_size = 500_000  # Process in chunks to avoid memory issues with large books
    for i in range(0, len(text), chunk_size):
        chunk = text[i : i + chunk_size]
        doc = nlp(chunk)
        for ent in doc.ents:
            # Normalize entity names by stripping whitespace and converting to title case
            name = ent.text.strip().replace("\n", " ").title()
            name = " ".join(name.split())  # Collapse multiple spaces
            # Skip very short entities that are likely not meaningful
            if len(name) < 3:
                continue
            # Skip names with more than 4 words, which are likely not character names
            if len(name.split()) > 4:
                continue
            if re.search(r"[_\)\(—\"\\]", name):
                continue
            if name.endswith("'S"):
                continue
            # if name have \n
            if "\n" in name:
                continue
            # Skip false positives
            if name.lower() in FALSE_POSITIVE:
                continue
            if any(char.isdigit() for char in name):
                continue

            if ent.label_ in ["PERSON", "ORG"]:
                characters[name] = characters.get(name, 0) + 1
            elif ent.label_ in ["GPE", "LOC"]:
                locations[name] = locations.get(name, 0) + 1

    sorted_characters = sorted(characters, key=characters.get, reverse=True)
    sorted_locations = sorted(locations, key=locations.get, reverse=True)

    return {
        "characters": sorted_characters,
        "locations": sorted_locations,
    }
