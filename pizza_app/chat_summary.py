"""Pure helpers for rendering the chat summary display."""


def summary_lines(summary_text: str | None):
    """Return the exact display lines for the current conversation summary.

    The returned strings preserve the existing Georgian user-facing text and the
    leading newline placement used by the chat loop.
    """
    if not summary_text:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", summary_text]
