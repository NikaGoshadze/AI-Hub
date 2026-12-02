"""Pure helpers for rendering chat summary output."""


def summary_lines(summary: str | None) -> list[str]:
    """Return the print-ready lines for the current conversation summary.

    Missing and empty summaries share the same output.
    """
    if not summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", summary]
