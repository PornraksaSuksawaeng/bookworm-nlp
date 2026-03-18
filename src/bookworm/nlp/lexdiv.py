from collections import Counter


def lex_div(tokens: list[str]) -> dict[str, float]:
    if not tokens:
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

    return {
        "tok": tok,
        "typ": typ,
        "hap": hap,
        "ttr": round(ttr, 4),
        "mwl": round(mwl, 4),
        "mwf": round(mwf, 4),
    }
