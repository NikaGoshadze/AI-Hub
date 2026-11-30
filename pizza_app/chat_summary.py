"""Helpers for formatting the conversation summary output."""


def summary_lines(summary: str | None) -> list[str]:
    """Return the printable lines for the summary command.

    Missing and empty summaries use the same fallback message.
    """
    if not summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return [
        "\n--- მიმდინარე საუბრის ისტორია ---",
        summary,
    ]
