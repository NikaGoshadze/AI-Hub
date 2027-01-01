"""Pure chat summary helpers for the pizza app."""


def summary_lines(summary: str | None) -> list[str]:
    """Return the printable lines for the current conversation summary.

    Missing or empty summaries keep the existing one-line system message.
    Populated summaries keep the existing header and preserve the summary text
    exactly as provided.
    """
    if not summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", summary]
