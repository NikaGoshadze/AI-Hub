"""Pure helpers for rendering chat summary output."""


NO_HISTORY_MESSAGE = "[System: ჯერ საუბრის ისტორია არ არის.]"
SUMMARY_HEADER = "--- მიმდინარე საუბრის ისტორია ---"


def summary_lines(summary):
    """Return the printable lines for the summary command.

    Missing, empty, and other falsy summaries map to the existing no-history
    message. Populated summaries map to the existing header and exact summary
    text.
    """
    if not summary:
        return ["", NO_HISTORY_MESSAGE]
    return ["", SUMMARY_HEADER, summary]
