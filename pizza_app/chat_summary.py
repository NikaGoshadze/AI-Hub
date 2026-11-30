"""Pure helpers for rendering the chat summary output."""


def summary_lines(summary: str | None) -> list[str]:
    """Return the lines printed for the summary command.

    The output preserves the current Georgian user-facing strings and leading
    newline placement used by the chatbot loop.
    """
    if not summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", summary]
