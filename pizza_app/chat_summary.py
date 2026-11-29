"""Pure helpers for rendering chatbot summary output."""


def summary_lines(summary):
    """Return the exact lines to print for the current conversation summary.

    Missing or empty summaries produce the single-line system message.
    Populated summaries produce the header line followed by the summary text
    unchanged.
    """
    if not summary:
        return ["[System: ჯერ საუბრის ისტორია არ არის."]

    return ["--- მიმდინარე საუბრის ისტორია ---", summary]
