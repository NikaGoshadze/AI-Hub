"""Pure helpers for rendering the pizza app conversation summary."""


def summary_lines(current_summary):
    """Return the exact lines printed for the !summary command.

    A missing summary and an explicitly empty summary are treated the same.
    """
    if not current_summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", current_summary]
