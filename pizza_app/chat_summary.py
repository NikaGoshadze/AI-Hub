"""Pure helpers for rendering chat summary output."""


def summary_lines(current_summary):
    """Return the lines printed for the summary command.

    Missing and empty summaries are treated the same and return the no-history
    message.
    """
    if not current_summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", current_summary]
