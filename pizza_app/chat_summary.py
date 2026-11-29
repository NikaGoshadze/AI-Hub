"""Pure chat summary helpers for the pizza app."""


def summary_lines(summary):
    """Return printable lines for the current conversation summary.

    Missing, empty, and other falsy summary values map to the existing
    no-history line. Populated summaries return the existing title line plus
    the summary text.
    """
    if not summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", summary]
