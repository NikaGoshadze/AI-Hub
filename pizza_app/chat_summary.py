"""Pure helpers for rendering conversation summary output."""


def summary_lines(summary):
    """Return the exact lines displayed for the !summary command.

    Missing and empty summaries are treated the same way.
    """
    if not summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]
    return ["\n--- მიმდინარე საუბრის ისტორია ---", summary]
