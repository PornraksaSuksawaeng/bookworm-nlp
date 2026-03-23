# Router for NLP analysis endpoints.
# Exposes endpoints that trigger NLP functions for a given book ID.
# Each endpoint calls the corresponding NLP module and returns the result as JSON.
# GET /analysis/lexdiv/{book_id}
# GET /analysis/summarize/{book_id}
# GET /analysis/entities/{book_id}
# GET /analysis/topics/{book_id}
# GET /analysis/similar/{book_id}
# GET /analysis/card/{book_id}

from fastapi import APIRouter

router = APIRouter()
