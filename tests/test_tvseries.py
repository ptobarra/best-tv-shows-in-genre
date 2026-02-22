"""Unit tests for the bestInGenre function from tvseries module.

Tests verify that the function correctly:
- Selects the highest-rated TV series across multiple paginated API responses
- Handles tie-breaking by lexicographic order
- Processes genre matching across all pages
"""

from unittest.mock import patch
from tvseries import bestInGenre


class FakeResp:
    """Mock HTTP response object for testing API calls."""

    def __init__(self, payload, status_code=200):
        self._payload = payload
        self.status_code = status_code

    def json(self):
        return self._payload

    def raise_for_status(self):
        if self.status_code >= 400:
            raise Exception("HTTP error")


def test_best_in_genre_picks_highest_rating_across_pages():
    """Test that bestInGenre selects the highest-rated show across pages."""
    page1 = {
        "page": 1,
        "total_pages": 2,
        "data": [
            {"name": "Show A", "genre": "Action, Drama", "imdb_rating": 8.0},
            {"name": "Show B", "genre": "Comedy", "imdb_rating": 9.5},
        ],
    }
    page2 = {
        "page": 2,
        "total_pages": 2,
        "data": [
            {"name": "Show C", "genre": "Action", "imdb_rating": 9.1},
        ],
    }

    def fake_get(url, params=None, timeout=None):
        if params is None:
            params = {}
        if params.get("page") == 1:
            return FakeResp(page1)
        if params.get("page") == 2:
            return FakeResp(page2)
        raise AssertionError("Unexpected page")

    with patch("tvseries.requests.get", side_effect=fake_get):
        assert bestInGenre("Action") == "Show C"


def test_best_in_genre_tie_breaks_by_alphabetical_name():
    """Test that bestInGenre selects the lexicographically smallest name when ratings tie.

    Verifies that when multiple shows share the same highest rating, the function
    returns the show with the alphabetically smallest name.
    """
    page1 = {
        "page": 1,
        "total_pages": 1,
        "data": [
            {"name": "Rick and Morty", "genre": "Animation", "imdb_rating": 9.2},
            {
                "name": "Avatar: The Last Airbender",
                "genre": "Animation",
                "imdb_rating": 9.2,
            },
        ],
    }

    def fake_get(url, params=None, timeout=None):
        return FakeResp(page1)

    with patch("tvseries.requests.get", side_effect=fake_get):
        assert bestInGenre("Animation") == "Avatar: The Last Airbender"
