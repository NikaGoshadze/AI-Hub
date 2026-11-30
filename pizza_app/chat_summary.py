"""Pure helpers for rendering pizza app chat summaries."""


def summary_lines(summary):
    """Return the printable lines for the current conversation summary.

    Missing and empty summaries are treated the same way.
    """
    if not summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", summary]
