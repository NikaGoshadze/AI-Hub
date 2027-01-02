"""Pure helpers for rendering pizza chat summary output."""


def summary_lines(summary: str | None) -> list[str]:
    """Return the exact CLI lines for the current summary state."""
    if summary is None or summary == "":
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]
    return ["\n--- მიმდინარე საუბრის ისტორია ---", summary]
