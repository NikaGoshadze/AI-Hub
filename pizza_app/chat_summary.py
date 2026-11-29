"""Pure helpers for formatting the pizza app conversation summary output."""


def summary_lines(summary):
    """Return the exact lines printed for the summary command.

    Missing and empty summaries use the existing unavailable-summary message.
    """
    if not summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", summary]
