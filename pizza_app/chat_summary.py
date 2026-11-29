"""Pure chat summary helpers for the pizza app."""


def summary_lines(summary: str):
    """Return the exact print-ready lines for the summary display."""
    if not summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", summary]
