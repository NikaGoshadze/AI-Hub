"""Pure helpers for displaying the pizza chat summary."""


def summary_lines(summary: str | None) -> list[str]:
    """Return the printable lines for the current conversation summary.

    Missing or empty summaries use the existing system message. Populated
    summaries use the existing header line followed by the summary text.
    """
    if not summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", summary]
