"""Helpers for rendering pizza chat summaries."""

NO_HISTORY_MESSAGE = "[System: ჯერ საუბრის ისტორია არ არის.]"
SUMMARY_HEADER = "--- მიმდინარე საუბრის ისტორია ---"


def summary_lines(current_summary) -> list[str]:
    """Return printable lines for the summary command.

    None and empty string are treated as the same no-history state.
    """
    if not current_summary:
        return ["\n" + NO_HISTORY_MESSAGE]
    return ["\n" + SUMMARY_HEADER, current_summary]
