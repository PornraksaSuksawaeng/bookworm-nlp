import re
import logging
from src.bookworm.cache import cache_result
from src.bookworm.fetcher import fetch_book_text
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.decomposition import TruncatedSVD, LatentDirichletAllocation

from src.bookworm.preprocessor import get_clean_tokens

logger = logging.getLogger(__name__)

def split_into_sections(book_id: int, chunk_size: int = 1000) -> list[list[str]]:
    """
        Splits a book into sections for topic modeling.
        Priority: Chapters detected -> else split into fixed-size token chunks.
    """

    logger.info(f"Topic split started for book ID {book_id}.")

    raw_text = fetch_book_text(book_id)
    clean_tokens = get_clean_tokens(book_id)
    logger.debug(f"Raw text length: {len(raw_text)} characters.")
    logger.debug(f"Clean tokens count: {len(clean_tokens)}.")

    chapters = re.split(r'\n\s*CHAPTER\s+[IVXLC\d]+', raw_text, flags=re.IGNORECASE)
    chapters = [c.strip() for c in chapters if len(c.strip()) >= 200]

    if len(chapters) >= 2:
        from src.bookworm.preprocessor import preprocess
        sections = []
        for chap in chapters:
            processed = preprocess(chap)
            if processed:
                sections.append(processed)
        logger.info(f"Split into {len(sections)} sections based on chapters.")
        return sections
    
    chunks = []
    for i in range(0, len(clean_tokens), chunk_size):
        chunk = clean_tokens[i:i + chunk_size]
        if len(chunk) >= 100:
            chunks.append(chunk)
    logger.info(f"Split into {len(chunks)} sections based on token chunks.")

    if not chunks:
        logger.warning(f"No valid sections found for book ID {book_id}.")

    return chunks

def compute_topics_lsa(sections: list[list[str]]) -> dict[int, list[str]]:
    """Computes topics using LSA (Truncated SVD)"""

    logger.info(f"Computing LSA topics for {len(sections)} sections.")

    vectorizer = TfidfVectorizer(
        max_features=2000,
        min_df=2,
        max_df=0.95,
    )

    sections_text = [" ".join(section) for section in sections]

    X = vectorizer.fit_transform(sections_text)

    svd = TruncatedSVD(n_components=len(sections), random_state=42)
    svd.fit(X)

    terms = vectorizer.get_feature_names_out()

    topics = {}
    for i, comp in enumerate(svd.components_):
        words = [terms[j] for j in comp.argsort()[-10:][::-1]]
        topics[i + 1] = words

    return topics

def compute_topics_lda(sections: list[list[str]]) -> dict[int, list[str]]:
    """Computes topics using LDA (Latent Dirichlet Allocation)"""

    logger.info(f"Computing LDA topics for {len(sections)} sections.")

    vectorizer = CountVectorizer(
        max_features=2000,
        min_df=2,
        max_df=0.95,
    )

    sections_text = [" ".join(section) for section in sections]

    X = vectorizer.fit_transform(sections_text)

    lda = LatentDirichletAllocation(n_components=len(sections), random_state=42, max_iter=15)
    lda.fit(X)

    terms = vectorizer.get_feature_names_out()

    topics = {}
    for i, comp in enumerate(lda.components_):
        words = [terms[j] for j in comp.argsort()[-10:][::-1]]
        topics[i + 1] = words

    return topics

@cache_result(cache_key="topics")
def compute_topics(book_id: int) -> dict[int, list[str]]:
    """Main function to compute topics for a given book ID."""
    sections = split_into_sections(book_id)
    lsa_topics = compute_topics_lsa(sections)

    return lsa_topics

def compare_topics(book_id: int):
    """Compares LSA and LDA topics for a given book ID. (BONUS)"""
    sections = split_into_sections(book_id)
    lsa_topics = compute_topics_lsa(sections)
    lda_topics = compute_topics_lda(sections)

    print("LSA Topics:")
    for topic_num, words in lsa_topics.items():
        print(f"Topic {topic_num}: {', '.join(words)}")

    print("\nLDA Topics:")
    for topic_num, words in lda_topics.items():
        print(f"Topic {topic_num}: {', '.join(words)}")

# if __name__ == "__main__":
    # print(split_into_sections(12))
    # print("LSA Topics:")
    # print(compute_topics_lsa(split_into_sections(11)))
    # print("LDA Topics:")
    # print(compute_topics_lda(split_into_sections(11)))
    # topics = compute_topics(11)
    # print(topics)