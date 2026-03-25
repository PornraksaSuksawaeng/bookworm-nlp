import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.trustedhost import TrustedHostMiddleware
from starlette.requests import Request

from api.routers import books, analysis


app = FastAPI(
    title="Bookworm API",
    description="NLP analysis API for Project Gutenberg books.",
)


def _split_csv(value: str) -> list[str]:
    return [part.strip() for part in value.split(",") if part.strip()]


# Security --------------------------------------------------------
# CORS: NEVER use allow_credentials=True with wildcard origins in production.
cors_allow_origins = _split_csv(
    os.getenv(
        "BOOKWORM_CORS_ALLOW_ORIGINS",
        "http://localhost:5173,http://localhost:3000",
    )
)
cors_allow_credentials = (
    os.getenv("BOOKWORM_CORS_ALLOW_CREDENTIALS", "false").lower() == "true"
)

if "*" in cors_allow_origins:
    cors_allow_origins = ["*"]
    cors_allow_credentials = False


allowed_hosts = _split_csv(os.getenv("BOOKWORM_ALLOWED_HOSTS", ""))
if allowed_hosts:
    app.add_middleware(TrustedHostMiddleware, allowed_hosts=allowed_hosts)


@app.middleware("http")
async def security_headers(request: Request, call_next):
    response = await call_next(request)

    response.headers.setdefault("X-Content-Type-Options", "nosniff")
    response.headers.setdefault("X-Frame-Options", "DENY")
    response.headers.setdefault("Referrer-Policy", "no-referrer")
    response.headers.setdefault(
        "Permissions-Policy", "geolocation=(), microphone=(), camera=()"
    )
    response.headers.setdefault("Cross-Origin-Opener-Policy", "same-origin")

    # Only set HSTS when the request is actually HTTPS.
    if request.url.scheme == "https":
        response.headers.setdefault(
            "Strict-Transport-Security", "max-age=31536000; includeSubDomains"
        )

    return response


app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_allow_origins,
    allow_credentials=cors_allow_credentials,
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
