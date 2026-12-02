"""Pure helpers for rendering the pizza app conversation summary."""


def summary_lines(summary):
    """Return the exact console lines for a summary value.

    Missing and empty summaries are treated the same way.
    """
    if not summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", summary]
