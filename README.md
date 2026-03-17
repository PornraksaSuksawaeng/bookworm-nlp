# Bookworm

> `< NESTED LITERARY PUZZLES />` — A lightweight NLP engine that turns books into structured **book cards**.

Built for [Through the Looking-Glass](https://gutenberg.org/), a startup helping publishers and editors quickly make sense of large book catalogs — without reading them entirely.

---

## What is Bookworm?

Bookworm is a Python CLI tool that fetches books from [Project Gutenberg](https://www.gutenberg.org/) and performs NLP analysis on them. It produces compact, structured **book cards** containing:

- **Lexical diversity** metrics (vocabulary richness)
- **Topic modeling** (main themes per section)
- **Named entity recognition** (characters & locations)
- **Summarization** (concise overview)
- **Book similarity** (recommendation system)

```bash
python bookworm.py --card 11
# Returns a full book card for Alice's Adventures in Wonderland
```

---

## Quick Start

### Requirements

- Python 3.11+
- [Poetry](https://python-poetry.org/docs/#installation)

### Installation

```bash
git clone git@github.com:EpitechBachelorPromo2028/B-AIA-200-MPL-2-1-aliceinwonderland-1.git bookworm
cd bookworm

# Install Poetry if not already installed
curl -sSL https://install.python-poetry.org | python3 -
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc

# Install dependencies
poetry install

# Activate the virtual environment
poetry env activate
source <output of above>

# Download spaCy model (required for NER)
poetry run python -m spacy download en_core_web_sm

# Install pre-commit hooks
poetry run pre-commit install
```

### Usage

```bash
# Lexical diversity
python bookworm.py --lexdiv 11

# Topic modeling
python bookworm.py --topics 11

# Named entity recognition
python bookworm.py --entities 11

# Book summarization
python bookworm.py --summarize 11

# Similar books
python bookworm.py --similar 11

# Full book card (aggregates all of the above)
python bookworm.py --card 11
```

Replace `11` with any supported book ID (see [Supported Books](#supported-books)).

### With Docker

```bash
docker-compose up
# API available at http://localhost:8000
# Frontend available at http://localhost:5173
```

---

## CLI Reference

| Command | Description | Output |
|---|---|---|
| `--lexdiv <ID>` | Lexical diversity metrics | `{tok, typ, hap, ttr, mwl, mwf}` |
| `--topics <ID>` | Top-10 words per section | `{1: [w1…w10], 2: […], …}` |
| `--entities <ID>` | Characters & locations | `{characters: […], locations: […]}` |
| `--summarize <ID>` | Short book summary | `string` |
| `--similar <ID>` | 5 most similar books | `[title1, …, title5]` |
| `--card <ID>` | Full book card | Combined dict of all above |

---

## Project Structure

```
bookworm/
├── bookworm.py                  # CLI entry point (Click)
├── pyproject.toml               # Poetry: deps, scripts, tool config
├── README.md
├── CONTRIBUTING.md              # Git workflow & contribution guide
├── .pre-commit-config.yaml      # Black + Ruff hooks
├── .gitignore
│
├── src/bookworm/                # All importable Python code
│   ├── __init__.py
│   ├── fetcher.py               # Gutenberg API client
│   ├── cache.py                 # joblib caching decorator
│   ├── preprocessor.py          # Tokenization, stopwords, text cleaning
│   ├── card.py                  # --card aggregator
│   └── nlp/
│       ├── __init__.py
│       ├── lexdiv.py            # --lexdiv
│       ├── topics.py            # --topics
│       ├── entities.py          # --entities
│       ├── summarizer.py        # --summarize
│       └── similarity.py        # --similar
│
├── data/
│   ├── books/                   # Raw .txt files from Gutenberg
│   ├── cache/                   # joblib cached results (.gitignored)
│   └── covers/                  # Book cover images — bonus (.gitignored)
│
├── tests/
│   ├── conftest.py              # Shared pytest fixtures
│   ├── test_lexdiv.py
│   ├── test_topics.py
│   ├── test_entities.py
│   ├── test_summarizer.py
│   ├── test_similarity.py
│   └── test_card.py
│
├── diagrams/                    # REQUIRED: one pipeline diagram per NLP task
│   ├── lexdiv_pipeline.png
│   ├── topics_pipeline.png
│   ├── entities_pipeline.png
│   ├── summarizer_pipeline.png
│   └── similarity_pipeline.png
│
├── api/                         # Bonus: FastAPI wrapper
│   ├── main.py
│   └── routers/
│       ├── books.py
│       └── analysis.py
│
├── frontend/                    # Bonus: tech stack TBD
│
├── docker/
│   ├── Dockerfile               # API container
│   ├── Dockerfile.frontend      # Frontend container
│   └── docker-compose.yml       # Local dev orchestration
│
└── .github/
    └── workflows/
        └── ci.yml               # GitHub Actions: lint + test + deploy
```

---

## Supported Books

| ID | Title | Category |
|---|---|---|
| 11 | Alice's Adventures in Wonderland | Children / Young Adult |
| 12 | Through the Looking-Glass | Children / Young Adult |
| 16 | Peter Pan | Children / Young Adult |
| 55 | The Wonderful Wizard of Oz | Children / Young Adult |
| 113 | The Secret Garden | Children / Young Adult |
| 120 | Treasure Island | Children / Young Adult |
| 236 | The Jungle Book | Children / Young Adult |
| 108 | The Return of Sherlock Holmes | Crime, Mystery & Thriller |
| 834 | The Memoirs of Sherlock Holmes | Crime, Mystery & Thriller |
| 863 | The Mysterious Affair at Styles | Crime, Mystery & Thriller |
| 1661 | The Adventures of Sherlock Holmes | Crime, Mystery & Thriller |
| 61262 | Poirot Investigates | Crime, Mystery & Thriller |
| 69087 | The Murder of Roger Ackroyd | Crime, Mystery & Thriller |
| 70114 | The Big Four | Crime, Mystery & Thriller |
| 35 | The Time Machine | Science-Fiction & Fantasy |
| 36 | The War of the Worlds | Science-Fiction & Fantasy |
| 84 | Frankenstein | Science-Fiction & Fantasy |
| 159 | The Island of Doctor Moreau | Science-Fiction & Fantasy |
| 164 | Twenty Thousand Leagues Under the Sea | Science-Fiction & Fantasy |
| 345 | Dracula | Science-Fiction & Fantasy |
| 68283 | The Call of Cthulhu | Science-Fiction & Fantasy |

---

## Running Tests

```bash
# Run all tests
poetry run pytest tests/ -v

# Run tests for a specific module
poetry run pytest tests/test_lexdiv.py -v

# Run with coverage report
poetry run pytest tests/ --cov=src/bookworm --cov-report=term-missing
```

---

## Code Quality

```bash
# Format
poetry run black .

# Lint and auto-fix
poetry run ruff check . --fix

# Run both before pushing
poetry run black . && poetry run ruff check .
```

Pre-commit hooks run automatically on every `git commit`. Install them once with:

```bash
poetry run pre-commit install
```

---

## Deployment

### Local (Docker Compose)

```bash
docker-compose up --build
```

| Service | URL |
|---|---|
| FastAPI (API) | http://localhost:8000 |
| Swagger docs | http://localhost:8000/docs |
| Frontend | http://localhost:5173 |

### Production (AWS)

The `main` branch auto-deploys via GitHub Actions:

1. Builds and pushes Docker image to **Amazon ECR**
2. Updates the **ECS Fargate** service with the new image
3. Frontend deployed to **S3 + CloudFront**

### Alternative (Railway / Render)

Connect the repo to [Railway](https://railway.app) or [Render](https://render.com) for a fast demo deployment — both support Docker and auto-deploy on `git push`.

---

## Team

| Name | Role |
|---|---|
| **Pornraksa** | Data layer · NER · Book card · Docker |
| **Léo** | Lexical diversity · Summarization · API · Frontend |
| **Mathis** | Data layer · Topic modeling · Similarity |

→ See [CONTRIBUTING.md](./CONTRIBUTING.md) for the full Git workflow, branch strategy, commit conventions, and PR rules.

---

## License

This project was built as part of the **Alice in Wonderland** module at [Epitech](https://www.epitech.eu/).

---

*March 2025 · Epitech · `< NESTED LITERARY PUZZLES />`*