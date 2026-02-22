"""Select the highest-rated TV series name for a requested genre.

The script queries the paginated HackerRank mock API and returns the best
series title in the given genre. If multiple series share the top rating,
the lexicographically smallest name is returned.
"""

import requests
from typing import Optional

BASE_URL = "https://jsonmock.hackerrank.com/api/tvseries"


def _genre_matches(show_genre: str, target: str) -> bool:
    """Return whether a show's genre list contains the target genre.

    Args:
        show_genre: Comma-separated genres (for example:
            ``"Action, Adventure, Drama"``).
        target: Genre to match (for example: ``"Action"``).

    Returns:
        True if ``target`` exists as a normalized token in ``show_genre``,
        otherwise False.
    """
    tokens = [g.strip().lower() for g in show_genre.split(",")]
    return target.lower() in tokens


def bestInGenre(genre: str) -> str:
    """Return the best TV series name for the provided genre.

    Selection rules:
    1. Highest ``imdb_rating`` wins.
    2. If ratings tie, the alphabetically smallest ``name`` wins.

    The function fetches all pages from the API endpoint defined by
    ``BASE_URL``.

    Args:
        genre: Genre to search for.

    Returns:
        The selected TV series name. Returns an empty string if no matching
        entry is found.
    """
    # Best candidate tracked as: (rating, name)
    # We want highest rating; on tie choose alphabetically smallest name.
    best_rating: float = float("-inf")
    best_name: Optional[str] = None

    # 1) Fetch first page to learn how many total pages exist
    resp = requests.get(BASE_URL, params={"page": 1}, timeout=10)
    resp.raise_for_status()
    payload = resp.json()

    total_pages = payload.get("total_pages", 0)

    # Helper to process a page payload
    def process_page(page_payload: dict) -> None:
        """Update nonlocal best candidate using one API page payload."""
        nonlocal best_rating, best_name

        for show in page_payload.get("data", []):
            show_genre = show.get("genre", "")
            if not _genre_matches(show_genre, genre):
                continue

            rating = show.get("imdb_rating", None)
            name = show.get("name", None)
            if rating is None or name is None:
                continue

            # Update best
            if rating > best_rating or (
                rating == best_rating and (best_name is None or name < best_name)
            ):
                best_rating = rating
                best_name = name

    # Process page 1
    process_page(payload)

    # 2) Process remaining pages
    for page in range(2, total_pages + 1):
        resp = requests.get(BASE_URL, params={"page": page}, timeout=10)
        resp.raise_for_status()
        process_page(resp.json())

    # If nothing matched, return empty string (or raise). HackerRank usually expects something exists.
    return best_name or ""
