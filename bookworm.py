import nltk
import logging
import click

# LOGGING CONFIGURATION

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s — %(message)s",
    datefmt="%H:%M:%S",
)

logger = logging.getLogger(__name__)

# NTLK RESSOURCES

nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)
nltk.download("stopwords", quiet=True)
nltk.download("wordnet", quiet=True)
nltk.download("omw-1.4", quiet=True)

# CLI


def print_result(result):
    click.echo("\n" + "-" * 40)
    click.echo(result)


@click.command()
@click.option("--lexdiv", type=int, metavar="ID", help="Lexical diversity metrics")
@click.option("--topics", type=int, metavar="ID", help="Topic modeling.")
@click.option("--entities", type=int, metavar="ID", help="Named entity recognition.")
@click.option("--summarize", type=int, metavar="ID", help="Book summarization.")
@click.option("--similar", type=int, metavar="ID", help="Similar books.")
@click.option("--card", type=int, metavar="ID", help="Full book card.")
def cli(lexdiv, topics, entities, summarize, similar, card):
    if lexdiv:
        from src.bookworm.nlp.lexdiv import compute_lexdiv

        result = compute_lexdiv(lexdiv)
        print_result(result)
    if topics:
        from src.bookworm.nlp.topics import compute_topics

        result = compute_topics(topics)
        print_result(result)
    if entities:
        from src.bookworm.nlp.entities import compute_entities

        result = compute_entities(entities)
        print_result(result)
    if summarize:
        from src.bookworm.nlp.summarizer import compute_summarize

        result = compute_summarize(summarize)
        print_result(result)
    if similar:
        from src.bookworm.nlp.similarity import compute_similarity

        result = compute_similarity(similar)
        print_result(result)
    if card:
        from src.bookworm.card import compute_card

        result = compute_card(card)
        print_result(result)


# ENTRY POINT

if __name__ == "__main__":
    cli()
