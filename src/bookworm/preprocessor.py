import requests
import re
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem  import WordNetLemmatizer

STOPWORDS = set(stopwords.words("english"))
lemmatizer = WordNetLemmatizer()

book = requests.get("https://www.gutenberg.org/cache/epub/15/pg15.txt").text

def strip_gutemberg(text:str) -> str:
    """Remove Project Gutenberg header and footer blocks."""
    start = re.search(r"\*\*\* START OF THE PROJECT GUTENBERG EBOOK.*?\*\*\*", text)
    if start:
        text = text[start.end():]

    end = re.search(r"\*\*\* END OF THE PROJECT GUTENBERG EBOOK.*?\*\*\*", text)
    if end:
        text = text[:end.start()]
    return text.strip()

def tokenize(text:str) -> list:
    """Split the text into raw tokens."""
    return word_tokenize(text)

def normalize(tokens:list) -> list:
    """Lowercase tokens and remove punctuation and digits."""
    return [token.lower() for token in tokens if token.isalpha()]

def clean_tokens(tokens:list) -> list:
    """Remove stopwords and lemmatize tokens."""
    return [lemmatizer.lemmatize(token) for token in tokens if token not in STOPWORDS]

def preprocess(text:str) -> dict:
    """Full preprocessing pipeline.

    Returns a dict with:
    - raw_text     : cleaned text (for summarization) (STEP 1)
    - tokens       : normalized tokens (for lexical diversity) (STEP 2)
    - clean_tokens : stopword-removed, lemmatized tokens (for topics/similarity) (STEP 3)
    """

    clean_text = strip_gutemberg(text)
    tokens_raw= tokenize(clean_text)
    tokens_norm = normalize(tokens_raw)
    tokens_clean= clean_tokens(tokens_norm)

    return {
        "raw_text": clean_text,
        "tokens": tokens_norm,
        "clean_tokens": tokens_clean
    }


print(preprocess(book)["clean_tokens"])