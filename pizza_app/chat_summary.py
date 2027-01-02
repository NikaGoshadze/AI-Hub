"""Pure helpers for formatting pizza chat summary output."""


def summary_lines(current_summary):
    if not current_summary:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]
    return ["\n--- მიმდინარე საუბრის ისტორია ---", current_summary]
