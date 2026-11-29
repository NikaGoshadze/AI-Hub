"""Pure helpers for formatting chatbot summary output."""


def summary_lines(summary):
    """Return the printable lines for the current conversation summary.

    Missing and explicitly empty summaries share the same system message.
    Populated summaries preserve the leading newline on the first line.
    """
    if not summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", summary]
