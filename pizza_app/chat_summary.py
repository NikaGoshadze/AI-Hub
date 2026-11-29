"""Pure helpers for formatting chat summary output."""


def summary_lines(summary):
    """Return the exact lines to print for a chat summary."""
    if not summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", summary]
