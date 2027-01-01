"""Pure summary display helpers for the pizza app."""


def summary_lines(current_summary):
    """Return the exact lines the chat loop should print for a summary.

    Missing and empty summaries share the same output, matching the current
    falsy check in the chat loop.
    """
    if not current_summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის."]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", current_summary]
