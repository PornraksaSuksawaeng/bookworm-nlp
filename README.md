# Bookworm

> `< NESTED LITERARY PUZZLES />` — A lightweight NLP engine that turns books into structured **book cards**.

Built for [Through the Looking-Glass](https://gutenberg.org/), a startup helping publishers and editors quickly make sense of large book catalogs — without reading them entirely.

---

## What is Bookworm?

Bookworm is a Python CLI tool that fetches books from [Project Gutenberg](https://www.gutenberg.org/) and performs NLP analysis on them. It produces compact, structured **book cards** containing:

- **Lexical diversity** metrics (vocabulary richness — tok, typ, hap, ttr, mwl, mwf)
- **Topic modeling** (main themes per section using TF-IDF + LSA)
- **Named entity recognition** (characters & locations via spaCy)
- **Summarization** (extractive summary via sumy LSA)
- **Book similarity** (cosine similarity — works for any Gutenberg ID)

```bash
python bookworm.py --card 11
# Returns a full book card for Alice's Adventures in Wonderland
```

---

## Quick Start

### Requirements

- Python 3.11+
- [Poetry](https://python-poetry.org/docs/#installation)

> **Important:** Python 3.14 is not supported — spaCy is incompatible with Python 3.14. Use Python 3.11.

### Installation

```bash
git clone git@github.com:EpitechBachelorPromo2028/B-AIA-200-MPL-2-1-aliceinwonderland-1.git bookworm
cd bookworm

# Install Poetry if not already installed
curl -sSL https://install.python-poetry.org | python3 -
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc

# Install Python 3.11 via pyenv
brew install pyenv
pyenv install 3.11.9
pyenv local 3.11.9

# Install dependencies
poetry env use 3.11.9
poetry install

# Activate the virtual environment
poetry env activate
source <output of above>

# Download spaCy model (required for NER)
poetry run python -m spacy download en_core_web_sm

# Download NLTK data (required for preprocessing)
poetry run python -c "
import nltk
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('omw-1.4')
"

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

# Similar books (works for any valid Gutenberg ID)
python bookworm.py --similar 11

# Full book card (aggregates all of the above)
python bookworm.py --card 11
```

Replace `11` with any valid Gutenberg book ID. The first call downloads and processes the book — subsequent calls are instant from cache.

> **Note:** The first call to `--card` or `--similar` takes 30–60 seconds as all NLP modules run and results are cached. Every subsequent call is instant.

### With Docker

```bash
docker-compose up --build
# API available at http://localhost:8000
# Swagger docs at http://localhost:8000/docs
# Frontend available at http://localhost:5173
```

---

## CLI Reference

| Command | Description | Output |
|---|---|---|
| `--lexdiv <ID>` | Lexical diversity metrics | `{tok, typ, hap, ttr, mwl, mwf}` |
| `--topics <ID>` | Top-10 words per section | `{1: [w1…w10], 2: […], 3: […], ...}` |
| `--entities <ID>` | Characters & locations | `{characters: […], locations: […]}` |
| `--summarize <ID>` | 3-sentence book summary | `string` |
| `--similar <ID>` | 5 most similar books from corpus | `[title1, …, title5]` |
| `--card <ID>` | Full book card | Combined dict of all above |

---

## API Reference

The FastAPI wrapper exposes all NLP modules over HTTP. Start it with:

```bash
poetry run uvicorn api.main:app --reload --host 0.0.0.0 --port 8000
```

### Books

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/health` | Health check (used by AWS ALB) |
| `GET` | `/books/` | List all 21 curated books with IDs and titles |
| `GET` | `/books/{id}` | Metadata for a book from Gutendex |
| `GET` | `/books/{id}/text` | Raw text of a book |

### Analysis

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/analysis/{id}/lexdiv` | Lexical diversity metrics |
| `GET` | `/analysis/{id}/topics` | Topic modeling results |
| `GET` | `/analysis/{id}/entities` | Named entities (characters + locations) |
| `GET` | `/analysis/{id}/summarize` | 3-sentence book summary |
| `GET` | `/analysis/{id}/similarity` | 5 most similar books |
| `GET` | `/analysis/{id}/card` | Full book card (aggregates all above) |

> All endpoints accept any valid Gutenberg book ID. Interactive Swagger docs available at `http://localhost:8000/docs`.

### Environment variables

| Variable | Default | Description |
|---|---|---|
| `BOOKWORM_DATA_DIR` | `data` | Path to data directory (books + cache) |
| `BOOKWORM_CORS_ALLOW_ORIGINS` | `http://localhost:5173,http://localhost:3000` | Comma-separated list of allowed CORS origins |
| `BOOKWORM_CORS_ALLOW_CREDENTIALS` | `false` | Allow credentials in CORS requests |
| `BOOKWORM_ALLOWED_HOSTS` | _(none)_ | Comma-separated list of trusted hosts |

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
├── scratch.py                   # Local dev scratch file (gitignored)
│
├── src/bookworm/                # All importable Python code
│   ├── __init__.py
│   ├── fetcher.py               # Gutenberg API client + disk cache
│   ├── cache.py                 # joblib disk cache decorator
│   ├── preprocessor.py          # NLTK tokenization + stopwords + lemmatization
│   ├── card.py                  # --card aggregator (calls all NLP modules)
│   └── nlp/
│       ├── __init__.py
│       ├── lexdiv.py            # --lexdiv: tok, typ, hap, ttr, mwl, mwf
│       ├── topics.py            # --topics: TF-IDF + LSA topic modeling
│       ├── entities.py          # --entities: spaCy NER (characters + locations)
│       ├── summarizer.py        # --summarize: sumy LSA extractive summarization
│       └── similarity.py        # --similar: TF-IDF cosine similarity
│
├── data/
│   ├── books/                   # Downloaded .txt files from Gutenberg (gitignored)
│   ├── cache/                   # joblib cached NLP results (gitignored)
│   └── covers/                  # Book cover images — bonus (gitignored)
│
├── tests/
│   ├── conftest.py              # Shared pytest fixtures
│   ├── test_lexdiv.py           # Unit + integration tests
│   ├── test_topics.py
│   ├── test_entities.py
│   ├── test_summarizer.py
│   ├── test_similarity.py
│   └── test_card.py
│
├── diagrams/                    # Pipeline diagrams (one per NLP task)
│   ├── lexdiv_pipeline.png
│   ├── topics_pipeline.png
│   ├── entities_pipeline.png
│   ├── summarizer_pipeline.png
│   └── similarity_pipeline.png
│
├── api/                         # FastAPI REST wrapper
│   ├── main.py                  # App entry point, CORS, security headers, routers
│   ├── utils.py                 # Shared error handling helper
│   └── routers/
│       ├── books.py             # GET /books/, GET /books/{id}, GET /books/{id}/text
│       └── analysis.py          # All /analysis/{id}/* endpoints
│
├── frontend/                    # React frontend (feat/frontend)
│
├── docker/
│   ├── Dockerfile               # API container (python:3.11-slim)
│   └── docker-compose.yml       # Local dev orchestration
│
└── .github/
    └── workflows/
        └── ci.yml               # GitHub Actions: lint + test + deploy
```

---

## Caching

Bookworm uses a two-level disk cache via joblib:

| Cache file | What is cached |
|---|---|
| `data/books/{id}.txt` | Raw book text from Gutenberg |
| `data/cache/preprocessed_{id}.joblib` | Clean token list |
| `data/cache/lexdiv_{id}.joblib` | Lexical diversity metrics |
| `data/cache/topics_{id}.joblib` | Topic modeling results |
| `data/cache/entities_{id}.joblib` | Named entities |
| `data/cache/summarize_{id}.joblib` | Book summary |
| `data/cache/similarity_{id}.joblib` | Similar book titles |
| `data/cache/card_{id}.joblib` | Full book card |
| `data/cache/similarity_matrix_0.joblib` | 21×21 cosine similarity matrix |

All cache files are gitignored. In Docker, the `data/` directory is mounted as a volume so cache persists between container restarts.

---

## Supported Books

The curated catalog used for the similarity corpus and the `GET /books/` endpoint:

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

> All NLP endpoints also accept any valid Gutenberg book ID beyond this list.

---

## Running Tests

```bash
# Unit tests only — fast, no internet required
poetry run pytest tests/ -m "not integration" -v

# Integration tests — slow, requires internet
poetry run pytest tests/ -m integration -v

# Specific module
poetry run pytest tests/test_entities.py -v

# With coverage report
poetry run pytest tests/ -m "not integration" --cov=src/bookworm --cov-report=term-missing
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

Pre-commit hooks run Black and Ruff automatically on every `git commit`. Install them once with:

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

1. Runs lint + unit tests on every push
2. Builds Docker image and pushes to **Amazon ECR** on merge to `main`
3. Updates **ECS Fargate** service with the new image
4. Frontend built and deployed to **S3 + CloudFront**

**AWS services used:**

| Service | Role |
|---|---|
| ECS Fargate | Serverless container running the FastAPI API |
| Amazon ECR | Docker image registry |
| ALB | Load balancer + HTTPS termination |
| S3 + CloudFront | Frontend static file hosting + CDN |
| Route53 + ACM | DNS + SSL certificate |
| Secrets Manager | Environment variables and secrets |
| CloudWatch | Container logs (captures all `logger.info()` calls) |

### Alternative (Railway / Render)

For a fast demo deployment connect the repo to [Railway](https://railway.app) or [Render](https://render.com) — both support Docker and auto-deploy on `git push`.

---

## Team

| Name | Role |
|---|---|
| **Pornraksa** | Data layer · NER · Book card · Docker · CI/CD |
| **Léo** | Lexical diversity · Summarization · API · Frontend |
| **Mathis** | Data layer · Topic modeling · Similarity |

→ See [CONTRIBUTING.md](./CONTRIBUTING.md) for the full Git workflow, branch strategy, commit conventions, and PR rules.

---

## License

This project was built as part of the **Alice in Wonderland** module at [Epitech](https://www.epitech.eu/).

---

*March 2026 · Epitech · `< NESTED LITERARY PUZZLES />`*