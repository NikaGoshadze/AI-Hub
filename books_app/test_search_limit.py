import pytest

from books_app.search_limit import BOOK_SEARCH_LIMIT_ERROR, parse_book_search_limit


@pytest.mark.parametrize(
    "raw_value, expected",
    [
        (None, 3),
        ("1", 1),
        ("10", 10),
    ],
)
def test_parse_book_search_limit_accepts_missing_and_valid_values(raw_value, expected):
    assert parse_book_search_limit(raw_value) == expected


@pytest.mark.parametrize("raw_value", ["", "abc", "0", "11", "-1"])
def test_parse_book_search_limit_rejects_invalid_values(raw_value):
    with pytest.raises(ValueError, match=pytest.escape(BOOK_SEARCH_LIMIT_ERROR)):
        parse_book_search_limit(raw_value)
