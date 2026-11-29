"""Pure helpers for rendering chat summary output."""


def summary_lines(summary):
    """Return the exact lines to print for the summary command.

    Missing and empty values share the same no-history output.
    """
    if not summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", summary]
