import re
from src.bookworm.fetcher import fetch_book_text


from src.bookworm.preprocessor import get_clean_tokens

def split_into_sections(book_id: int, chunk_size: int = 1000) -> list[list[str]]:
    """
        Splits a book into sections for topic modeling.
        Priority: Chapters detected -> else split into fixed-size token chunks.
    """

    raw_text = fetch_book_text(book_id)
    clean_tokens = get_clean_tokens(book_id)

    chapters = re.split(r'\n\s*CHAPTER\s+[IVXLC\d]+', raw_text, flags=re.IGNORECASE)
    chapters = [c.strip() for c in chapters if len(c.strip()) >= 200]

    if len(chapters) >= 2:
        from src.bookworm.preprocessor import preprocess
        sections = []
        for chap in chapters:
            processed = preprocess(chap)
            if processed:
                sections.append(processed)
        print(f"Split into {len(sections)} sections based on chapters.")
        return sections
    
    chunks = []
    for i in range(0, len(clean_tokens), chunk_size):
        chunk = clean_tokens[i:i + chunk_size]
        if len(chunk) >= 100:
            chunks.append(chunk)
    print(f"Split into {len(chunks)} sections based on token chunks.")
    return chunks


if __name__ == "__main__":
    print(split_into_sections(12))