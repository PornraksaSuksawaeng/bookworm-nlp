import requests
import re
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem  import WordNetLemmatizer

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
    STOPWORDS = set(stopwords.words("english"))
    lemmatizer = WordNetLemmatizer()
    return [lemmatizer.lemmatize(token) for token in tokens if token not in STOPWORDS]


print(clean_tokens(normalize(tokenize(book))))