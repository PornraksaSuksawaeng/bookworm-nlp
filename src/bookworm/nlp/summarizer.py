import logging

from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lsa import LsaSummarizer
from sumy.nlp.stemmers import Stemmer
from sumy.utils import get_stop_words

logger = logging.getLogger(__name__)


# NOTE: compute_summarize uses raw text (not tokens) because sumy handles its own tokenization internally.
def compute_summarize(
    text: str, n_sentences: int = 3, language: str = "english"
) -> str:
    """
    Returns a summary of the given text using LSA extractive summarization.
    Selects the most representative sentences from the original text.
    """
    if not text:
        logger.error("summarize() called with empty text")
        raise ValueError("Text is empty")

    logger.info(f"Summarizing text ({len(text)} chars) into {n_sentences} sentences...")
    parser = PlaintextParser.from_string(text, Tokenizer(language))
    summarizer = LsaSummarizer(Stemmer(language))
    summarizer.stop_words = get_stop_words("english")
    summary = summarizer(parser.document, n_sentences)

    result = " ".join(str(sentence) for sentence in summary)
    logger.info("Summarization complete.")
    return result
