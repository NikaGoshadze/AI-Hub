"""Pure helpers for formatting the pizza chat summary output."""


def summary_lines(current_summary):
    """Return the print-ready Georgian summary lines.

    Missing and empty summaries share the same fallback output.
    """
    if not current_summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", current_summary]
