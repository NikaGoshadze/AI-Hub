"""Pure helpers for rendering chat summary output."""


def summary_lines(summary):
    """Return the exact lines to print for the chat summary branch.

    None and empty strings map to the no-history message. Any truthy summary
    value is rendered with the existing heading and the summary text.
    """
    if not summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", summary]
