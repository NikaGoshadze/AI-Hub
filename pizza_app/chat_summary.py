"""Pure chat summary formatting helpers for the pizza app."""


def summary_lines(summary_text):
    """Return the display lines for the current conversation summary."""
    if not summary_text:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", summary_text]
