"""Pure helpers for rendering chat summary output."""


def summary_lines(current_summary):
    """Return the exact lines printed for the summary command.

    Missing and empty summaries are treated the same in user-facing output.
    """
    if not current_summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", current_summary]
