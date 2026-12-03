"""Pure helpers for rendering pizza app summary output."""


def summary_lines(current_summary):
    """Return the lines to display for the current conversation summary."""
    if not current_summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", current_summary]
