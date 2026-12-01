"""Pure helpers for rendering the pizza app conversation summary."""


def summary_lines(summary):
    """Return the printable lines for the current conversation summary.

    Missing and empty summary values are treated identically.
    """
    if not summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", summary]
