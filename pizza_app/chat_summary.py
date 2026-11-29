"""Pure helpers for rendering chat summary output."""

from typing import Any, List


SUMMARY_HEADER = "--- მიმდინარე საუბრის ისტორია ---"
NO_HISTORY_MESSAGE = "[System: ჯერ საუბრის ისტორია არ არის.]"


def summary_lines(summary: Any) -> List[str]:
    """Return the exact printable lines for the summary command.

    Missing and empty values are treated identically.
    """
    if not summary:
        return ["", NO_HISTORY_MESSAGE]
    return ["", SUMMARY_HEADER, str(summary)]
