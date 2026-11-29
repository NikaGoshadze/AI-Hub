"""Pure helpers for rendering the pizza chat summary output."""


def summary_lines(current_summary: str):
    """Return the exact print-ready lines for the summary branch.

    The returned list is suitable for sequential printing or for use with
    ``print(..., sep='\n')``.
    """
    if not current_summary:
        return ["", "[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["", "--- მიმდინარე საუბრის ისტორია ---", current_summary]
