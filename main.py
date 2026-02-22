"""FastAPI application for querying the best TV series by genre.

This module provides a REST API endpoint that leverages the bestInGenre function
to return the highest-rated TV series for a requested genre from the HackerRank
mock API.

Endpoints:
    POST /best-show: Query the best TV series for a given genre
    GET /health: Health check endpoint
"""

from fastapi import FastAPI
from pydantic import BaseModel
from tvseries import bestInGenre

app = FastAPI(title="Best TV Shows API")


class GenreRequest(BaseModel):
    """Request model for genre query."""

    genre: str


class GenreResponse(BaseModel):
    """Response model containing the best show for a genre."""

    genre: str
    best_show: str


@app.get("/")
def root():
    """Return a basic welcome payload with a link to API documentation.

    Returns:
        dict: API greeting and docs endpoint path.
    """
    return {"message": "Best TV Shows API", "docs": "/docs"}


@app.post("/best-show")
def get_best_show(request: GenreRequest) -> GenreResponse:
    """Get the best TV series for a given genre.

    Args:
        request: GenreRequest containing the genre to search for.

    Returns:
        GenreResponse with the genre and the best show title.
    """
    best_show = bestInGenre(request.genre)
    return GenreResponse(genre=request.genre, best_show=best_show)


@app.get("/health")
def health_check():
    """Health check endpoint to verify API availability.

    Returns:
        dict: Status indicator.
    """
    return {"status": "ok"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
