"""Pure helpers for rendering the pizza chat summary output."""

SYSTEM_SUMMARY_EMPTY = "[System: ჯერ საუბრის ისტორია არ არის.]"
SYSTEM_SUMMARY_HEADING = "--- მიმდინარე საუბრის ისტორია ---"


def summary_lines(current_summary):
    """Return the printable lines for the current summary state.

    Treat None and the empty string as missing summary state.
    """
    if not current_summary:
        return (SYSTEM_SUMMARY_EMPTY,)
    return (SYSTEM_SUMMARY_HEADING, current_summary)
