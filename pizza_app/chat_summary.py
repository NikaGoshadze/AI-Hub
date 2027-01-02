"""Pure helpers for rendering pizza app chat summaries."""


def summary_lines(current_summary):
    """Return the exact lines shown for the current conversation summary."""
    if not current_summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", current_summary]
