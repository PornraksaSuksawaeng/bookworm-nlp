from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.routers import books, analysis


app = FastAPI(
    title="Bookworm API",
    description="NLP analysis API for Project Gutenberg books.",
)


# NOTE: In production, restrict origins to the actual frontend domain.
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "*"
    ],  # https://url.com - replace with actual frontend URL in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Routers ---------------------------------------------------------
app.include_router(books.router, prefix="/books", tags=["books"])
app.include_router(analysis.router, prefix="/analysis", tags=["analysis"])


# NOTE: AWS ECS pings this endpoint to check if the container is alive.
@app.get("/health")
def health():
    """Health check endpoint for Docker and AWS ECS."""
    return {"status": "ok"}
