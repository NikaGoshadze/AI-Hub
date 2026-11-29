"""Pure summary formatting helpers for the pizza app."""


def summary_lines(summary: str | None) -> list[str]:
    """Return the print-ready lines for the current conversation summary.

    Missing and empty summaries intentionally share the same output.
    """
    if not summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", summary]
