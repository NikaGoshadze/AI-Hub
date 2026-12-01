"""Helpers for formatting the pizza app summary output."""


_NO_HISTORY_LINE = "[System: ჯერ საუბრის ისტორია არ არის.]"
_SUMMARY_HEADER_LINE = "--- მიმდინარე საუბრის ისტორია ---"


def summary_lines(summary):
    """Return the printable lines for the summary command.

    Missing and explicitly empty summary values both produce the same
    no-history output.
    """
    if not summary:
        return ["", _NO_HISTORY_LINE]

    return ["", _SUMMARY_HEADER_LINE, summary]
