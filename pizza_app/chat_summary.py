"""Pure helpers for rendering the pizza chat summary output."""


def summary_lines(summary_text):
    """Return the printable lines for the current summary state.

    Missing and empty summary inputs share the same system message.
    """
    if not summary_text:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", summary_text]