import requests
import re
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem  import WordNetLemmatizer

STOPWORDS = set(stopwords.words("english"))
lemmatizer = WordNetLemmatizer()

book = requests.get("https://www.gutenberg.org/cache/epub/15/pg15.txt").text

def strip_gutemberg(text):
    start = re.search(r"\*\*\* START OF THE PROJECT GUTENBERG EBOOK.*?\*\*\*", text)
    if start:
        text = text[start.end():]

    end = re.search(r"\*\*\* END OF THE PROJECT GUTENBERG EBOOK.*?\*\*\*", text)
    if end:
        text = text[:end.start()]
    return text.strip()

def tokenize(text):
    return word_tokenize(text)

def normalize(tokens):
    return [token.lower() for token in tokens if token.isalpha()]

def clean_tokens(tokens):
    return [lemmatizer.lemmatize(token) for token in tokens if token not in STOPWORDS]

def preprocess(text):
    """
    Pipeline complet. Retourne un dict avec :
    - raw_text     : texte nettoyé (pour le résumé) (ETAPE 1)
    - tokens       : tokens normalisés (pour lexdiv) (ETAPE 2)
    - clean_tokens : tokens sans stopwords, lemmatisés (pour topics, similarity) (ETAPE 3)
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