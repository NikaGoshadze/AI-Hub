"""Pure helpers for rendering the pizza app conversation summary."""


def summary_lines(summary_text):
    """Return the exact lines printed for the conversation summary command."""
    if not summary_text:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", summary_text]
