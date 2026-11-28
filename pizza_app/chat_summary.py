"""Pure helpers for rendering chat summary output."""


def summary_lines(summary: str | None) -> list[str]:
    """Return the exact print lines for the summary view.

    Missing and empty summaries produce the same single line with the leading
    newline. Populated summaries produce the heading line plus the summary text
    line.
    """
    if not summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", summary]
