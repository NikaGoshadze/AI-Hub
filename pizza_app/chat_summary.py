"""Summary output helpers for the pizza app."""


def summary_lines(summary: str | None) -> list[str]:
    """Return the lines printed for the summary command."""
    if not summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]
    return ["\n--- მიმდინარე საუბრის ისტორია ---", summary]
