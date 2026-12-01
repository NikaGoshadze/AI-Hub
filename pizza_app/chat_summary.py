"""Pure helpers for rendering pizza chat summary output."""


SUMMARY_EMPTY_LINES = ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]
SUMMARY_HEADER_LINES = ["\n--- მიმდინარე საუბრის ისტორია ---"]


def summary_lines(current_summary):
    """Return the exact display lines for the current summary state."""
    if not current_summary:
        return SUMMARY_EMPTY_LINES
    return SUMMARY_HEADER_LINES + [current_summary]
