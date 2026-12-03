"""Pure helpers for rendering conversation summaries in the pizza app."""


_SYSTEM_MESSAGE = "[System: ჯერ საუბრის ისტორია არ არის.]"
_HEADER_MESSAGE = "--- მიმდინარე საუბრის ისტორია ---"


def summary_lines(summary_text):
    """Return the exact lines printed for the !summary command.

    Missing, empty, and falsey values all produce the same system message.
    Populated summaries produce the header line followed by the original text.
    """
    if not summary_text:
        return ["", _SYSTEM_MESSAGE]

    return ["", _HEADER_MESSAGE, summary_text]