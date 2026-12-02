"""Pure helpers for chat summary display."""


def summary_lines(current_summary):
    """Return the display lines for the current summary state."""
    if not current_summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", current_summary]
