from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from src.bookworm.preprocessor import get_clean_tokens
from src.bookworm.cache import cache_result

import numpy as np
import logging

logger = logging.getLogger(__name__)

BOOKS = {
    11:    "Alice's Adventures in Wonderland",
    12:    "Through the Looking-Glass",
    16:    "Peter Pan",
    55:    "The Wonderful Wizard of Oz",
    113:   "The Secret Garden",
    120:   "Treasure Island",
    236:   "The Jungle Book",
    108:   "The Return of Sherlock Holmes",
    834:   "The Memoirs of Sherlock Holmes",
    863:   "The Mysterious Affair at Styles",
    1661:  "The Adventures of Sherlock Holmes",
    61262: "Poirot Investigates",
    69087: "The Murder of Roger Ackroyd",
    70114: "The Big Four",
    35:    "The Time Machine",
    36:    "The War of the Worlds",
    84:    "Frankenstein",
    159:   "The Island of Doctor Moreau",
    164:   "Twenty Thousand Leagues under the Sea",
    345:   "Dracula",
    68283: "The Call of Cthulhu",
}


def build_similarity_matrix():
    """
    Builds and caches a cosine similarity matrix over the 21-book corpus.

    Downloads and preprocesses all corpus books if not already cached.
    Uses TF-IDF vectorization (max 5000 features) to represent each book
    as a vector, then computes pairwise cosine similarity.

    Returns a dict with:
        - "matrix"   : np.ndarray of shape (21, 21) — pairwise similarity scores
        - "book_ids" : list[int] — corpus book IDs in matrix row/column order
    """

    from src.bookworm.cache import _cache_exists, _load_cache, _save_cache

    cache_key = "similarity_matrix"
    sentinel_id = 0

    if _cache_exists(cache_key, sentinel_id):
        logger.info("Loading similarity matrix from cache...")
        return _load_cache(cache_key, sentinel_id)
    
    logger.info("Building similarity matrix — downloading all 21 books...")

    texts = []
    book_ids = list(BOOKS.keys())
    
    for book_id in book_ids:
        data = get_clean_tokens(str(book_id))
        text = " ".join(data)
        texts.append(text)

    vectorizer = TfidfVectorizer(max_features=5000)
    tfidf_matrix = vectorizer.fit_transform(texts)
    similarity_matrix = cosine_similarity(tfidf_matrix)

    results = {
        "matrix": similarity_matrix,
        "book_ids": book_ids,
    }
    
    _save_cache(cache_key, sentinel_id, results)
    logger.info("Similarity matrix built and cached.")
    
    return results


@cache_result("similarity")
def compute_similarity(book_id: int):
    """
    Returns the 5 most similar book titles to the given Gutenberg book ID.

    Works for any valid Gutenberg ID — not limited to the 21-book corpus.
    Results are sorted by decreasing cosine similarity.

    If the book is in the corpus, its row in the precomputed matrix is used directly.
    If the book is outside the corpus, it is vectorized on the fly using the same
    TF-IDF vocabulary, then compared against all 21 corpus vectors.

    Args:
        book_id: A valid Project Gutenberg book ID.

    Returns:
        A list of 5 book titles sorted by decreasing similarity.
    """

    logger.info(f"Computing similarity for book {book_id}...")

    data = build_similarity_matrix()
    matrix = np.array(data["matrix"])
    book_ids = data["book_ids"]

    if book_id in book_ids:
        idx = book_ids.index(book_id)
        scores = matrix[idx]

    else:
        logger.info(f"Book {book_id} not in corpus, vectorizing on the fly...")
        
        texts = [" ".join(get_clean_tokens(bid)) for bid in book_ids]
        vectorizer = TfidfVectorizer(max_features=5000)
        vectorizer.fit(texts)

        query_text = " ".join(get_clean_tokens(book_id))
        query_vector = vectorizer.transform([query_text])
        corpus_matrix_tfidf = vectorizer.transform(texts)

        scores = cosine_similarity(query_vector, corpus_matrix_tfidf)[0]

    results = []
    sorted_indices = np.argsort(scores)[::-1]
    for i in sorted_indices:
        if book_ids[i] != book_id:
            results.append(BOOKS[book_ids[i]])
        if len(results) >= 5:
            break

    if not results:
        logger.warning(f"No similar books found for book {book_id}.")
    
    return results