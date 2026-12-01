"""Pure chat summary helpers for the pizza app."""


def summary_lines(summary: str | None) -> list[str]:
    """Return the printable lines for the current conversation summary."""
    if not summary:
        return ["[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["--- მიმდინარე საუბრის ისტორია ---", summary]
