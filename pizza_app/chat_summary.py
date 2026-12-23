"""Helpers for rendering the chat summary output."""


def summary_lines(summary_text):
    if not summary_text:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    return ["\n--- მიმდინარე საუბრის ისტორია ---", summary_text]
