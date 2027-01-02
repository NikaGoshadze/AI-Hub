"""Pure helpers for rendering the pizza app conversation summary."""


def summary_lines(current_summary):
    """Return the printable lines for the current summary buffer value."""
    if not current_summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", current_summary]
