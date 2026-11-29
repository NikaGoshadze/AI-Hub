"""Pure helpers for rendering chat summary output."""


def summary_lines(summary):
    """Return the printable lines for the summary command.

    Preserves the current Georgian wording and leading newline formatting.
    """
    if not summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", summary]
