"""Pure helpers for rendering the chat summary output."""


NO_HISTORY_MESSAGE = "[System: ჯერ საუბრის ისტორია არ არის.]"
SUMMARY_HEADER = "--- მიმდინარე საუბრის ისტორია ---"


def summary_lines(summary_text):
    """Return print-ready lines for the current summary state.

    Missing, None, and empty summaries use the existing no-history message.
    Populated summaries return the existing header followed by the summary text.
    """
    if not summary_text:
        return ["\n" + NO_HISTORY_MESSAGE]
    return ["\n" + SUMMARY_HEADER, summary_text]
