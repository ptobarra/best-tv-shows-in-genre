"""Unit tests for the _genre_matches function from tvseries module.

Tests verify that genre matching is case-insensitive, handles exact token
matching, and correctly identifies when a genre is not present.
"""

from tvseries import _genre_matches


def test_genre_matches_exact_token():
    assert _genre_matches("Action, Adventure, Drama", "Action") is True


def test_genre_matches_case_insensitive():
    assert _genre_matches("Action, Adventure, Drama", "action") is True


def test_genre_does_not_match():
    assert _genre_matches("Action, Adventure, Drama", "Comedy") is False
