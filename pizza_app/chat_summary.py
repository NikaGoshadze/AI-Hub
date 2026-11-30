"""Pure summary display helpers for the pizza app."""


def summary_lines(summary):
    """Return the exact lines for displaying the current conversation summary."""
    if not summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return [
        "\n--- მიმდინარე საუბრის ისტორია ---",
        summary,
    ]
