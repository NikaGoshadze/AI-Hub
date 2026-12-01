"""Helpers for rendering pizza chatbot summary output."""


def summary_lines(current_summary):
    """Return the printable lines for the current summary state.

    A missing or explicitly empty summary produces the same fallback output.
    """
    if not current_summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", current_summary]
