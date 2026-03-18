import requests
import re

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
    pass

print(strip_gutemberg(book))