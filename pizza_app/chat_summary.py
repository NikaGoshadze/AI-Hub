"""Pure helpers for summary output formatting."""


def summary_lines(summary):
    """Return the exact lines printed for the !summary command."""
    if not summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]
    return ["\n--- მიმდინარე საუბრის ისტორია ---", summary]
