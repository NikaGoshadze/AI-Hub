"""Pure helpers for rendering the chat summary output."""


def summary_lines(summary_text):
    """Return the exact printable lines for the summary command output."""
    if not summary_text:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის."]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", summary_text]
