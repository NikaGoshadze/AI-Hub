BOOK_SEARCH_LIMIT_ERROR = "Error: BOOK_SEARCH_LIMIT must be an integer from 1 to 10."


def parse_book_search_limit(raw_value):
    if raw_value is None:
        return 3
    if raw_value == "":
        raise ValueError(BOOK_SEARCH_LIMIT_ERROR)
    try:
        limit = int(raw_value)
    except ValueError as exc:
        raise ValueError(BOOK_SEARCH_LIMIT_ERROR) from exc
    if limit < 1 or limit > 10:
        raise ValueError(BOOK_SEARCH_LIMIT_ERROR)
    return limit
