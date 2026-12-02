"""Pure helpers for presenting the pizza chat summary."""


def summary_lines(summary):
    """Return the exact lines for the current conversation summary view.

    Treat None and an empty string the same way so the caller can print the
    returned lines without additional branching.
    """
    if not summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]
    return ["\n--- მიმდინარე საუბრის ისტორია ---", summary]
