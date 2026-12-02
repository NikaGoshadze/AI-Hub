"""Pure helpers for rendering the pizza app conversation summary."""


def summary_lines(summary: str | None) -> list[str]:
    """Return the exact print-ready lines for the !summary branch."""
    if not summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", summary]
