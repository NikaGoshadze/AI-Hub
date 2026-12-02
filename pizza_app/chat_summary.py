"""Pure helpers for rendering the chat summary output."""


def summary_lines(summary):
    """Return the exact print-ready lines for the summary command.

    None and empty-string values are treated as missing summary history.
    """
    if not summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", summary]
