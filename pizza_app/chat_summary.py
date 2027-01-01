"""Pure chat summary helpers for the pizza app."""


def summary_lines(current_summary: str):
    """Return the printable lines for the current conversation summary."""
    if not current_summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", current_summary]
