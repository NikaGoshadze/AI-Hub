"""Pure helpers for rendering chat summary output."""


def summary_lines(current_summary):
    """Return the lines printed for the summary command.

    Missing or empty summaries use the existing Georgian message and keep the
    leading newline preserved.
    """
    if not current_summary:
        return "\n[System: ჯერ საუბრის ისტორია არ არის.]"

    return "\n--- მიმდინარე საუბრის ისტორია ---\n" + current_summary
