"""Pure summary display helpers for the pizza app."""


def summary_lines(summary):
    """Return the exact lines printed for the chatbot summary branch."""
    if not summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", summary]
