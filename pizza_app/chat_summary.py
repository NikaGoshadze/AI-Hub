"""Pure helpers for rendering chat summary output."""

from __future__ import annotations


def summary_lines(summary: str | None) -> list[str]:
    """Return the user-facing lines for the summary command.

    Missing and empty summaries are treated the same way to match the current
    falsey check used by the chat loop.
    """
    if not summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", summary]
