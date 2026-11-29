"""Pure helper for formatting chat summary output."""


def summary_lines(summary: str | None) -> list[str]:
    """Return the exact lines that the CLI prints for the summary command."""
    if not summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]
    return ["\n--- მიმდინარე საუბრის ისტორია ---", summary]
