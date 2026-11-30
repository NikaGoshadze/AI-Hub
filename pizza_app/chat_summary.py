"""Pure helpers for rendering pizza chat summary output."""


def summary_lines(current_summary):
    """Return the printable lines for the current summary state.

    Missing and empty summaries produce the existing no-history system message.
    Populated summaries produce the same header and summary body currently
    emitted by the chatbot loop.
    """
    if not current_summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", current_summary]
