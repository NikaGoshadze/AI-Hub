"""Pure helpers for rendering chat summary output."""

SUMMARY_ABSENT_LINE = "[System: ჯერ საუბრის ისტორია არ არის.]"
SUMMARY_PRESENT_HEADER = "--- მიმდინარე საუბრის ისტორია ---"


def summary_lines(summary):
    """Return printable lines for the current chat summary state.

    Missing and empty summaries are treated the same way.
    """
    if not summary:
        return ["", SUMMARY_ABSENT_LINE]
    return ["", SUMMARY_PRESENT_HEADER, summary]
