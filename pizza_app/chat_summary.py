"""Pure helpers for rendering the pizza app conversation summary."""


def summary_lines(current_summary: str | None) -> list[str]:
    """Return the exact printable lines for the !summary command."""
    if not current_summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]
    return ["\n--- მიმდინარე საუბრის ისტორია ---", current_summary]
