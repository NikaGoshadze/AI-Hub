"""Pure chat summary display helpers for the pizza app."""


_NO_HISTORY_LINE = "[System: ჯერ საუბრის ისტორია არ არის.]"
_SUMMARY_HEADER = "--- მიმდინარე საუბრის ისტორია ---"


def summary_lines(current_summary):
    """Return the exact lines to print for the current summary state."""
    if not current_summary:
        return ["\n" + _NO_HISTORY_LINE]
    return ["\n" + _SUMMARY_HEADER, current_summary]
