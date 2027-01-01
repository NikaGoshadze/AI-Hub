"""Pure chat summary formatting helpers for the pizza app."""


def summary_lines(summary_text):
    """Return the printable lines for the current conversation summary.

    None and empty string are treated the same, matching the existing summary
    command behavior.
    """
    if not summary_text:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", summary_text]
