"""Pure helpers for rendering the chat summary command output."""


def summary_lines(current_summary):
    """Return the printable lines for the !summary command.

    The helper preserves the current Georgian wording and leading newline
    behavior from the chatbot loop.
    """
    if not current_summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", current_summary]
