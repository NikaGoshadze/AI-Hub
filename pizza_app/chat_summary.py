"""Pure helpers for rendering chat summary output."""

from typing import Any, List


SUMMARY_HEADER = "--- მიმდინარე საუბრის ისტორია ---"
EMPTY_SUMMARY_MESSAGE = "[System: ჯერ საუბრის ისტორია არ არის.]"


def summary_lines(summary: Any) -> List[str]:
    """Return the printable lines for the current summary state.

    Missing and empty values are treated the same way.
    """
    if not summary:
        return ["", EMPTY_SUMMARY_MESSAGE]

    return ["", SUMMARY_HEADER, str(summary)]
