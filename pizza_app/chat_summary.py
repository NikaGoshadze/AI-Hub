"""Pure chat summary formatting helpers for the pizza app."""


def summary_lines(current_summary):
    """Return the exact print-ready lines for the current summary state."""
    if not current_summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", current_summary]
