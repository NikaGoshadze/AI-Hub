"""Pure helpers for formatting pizza chat summary output."""


def summary_lines(current_summary):
    """Return the printable lines for the current conversation summary.

    Missing or empty summaries map to the existing Georgian fallback line.
    Populated summaries map to the existing header line followed by the raw
    summary text.
    """
    if not current_summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", current_summary]
