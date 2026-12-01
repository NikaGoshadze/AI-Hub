"""Summary formatting helpers for the pizza app."""


def summary_lines(summary_text: str):
    """Return the printable lines for the summary command.

    Missing and empty summaries are treated equivalently.
    """
    if not summary_text:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", summary_text]
