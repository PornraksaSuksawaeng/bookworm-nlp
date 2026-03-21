import logging

from collections import Counter

logger = logging.getLogger(__name__)


def compute_lexdiv(tokens: list[str]) -> dict[str, float]:
    """
    Returns  lexical diversity metrics as a dict with:
    - tok : total number of word tokens
    - typ : number of unique word tokens
    - hap : number of word tokens occurring only once
    - ttr : number of unique word tokens divided by number of word tokens
    - mwl : mean number of characters per word token
    - mwf : number of word tokens divided by number of unique word tokens
    """
    if not tokens:
        logger.error("lex_div() called with empty token list")
        raise ValueError("Token list is empty")

    freq = Counter(tokens)

    tok = len(tokens)  # total number of word tokens
    typ = len(freq)  # number of unique word tokens
    hap = sum(
        1 for count in freq.values() if count == 1
    )  # number of word tokens occurring only once
    ttr = typ / tok  # number of unique words tokens divided by number of word tokens
    mwl = (
        sum(len(token) for token in tokens) / tok
    )  # mean number of characters per word token
    mwf = tok / typ  # number of word token divided by number of unique word tokens

    logger.info("Lexical diversity computation complete.")
    return {
        "tok": tok,
        "typ": typ,
        "hap": hap,
        "ttr": round(ttr, 4),
        "mwl": round(mwl, 4),
        "mwf": round(mwf, 4),
    }
