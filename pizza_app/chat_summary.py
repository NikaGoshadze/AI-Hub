"""Pure helpers for rendering pizza chat summaries."""


def summary_lines(summary_text):
    if not summary_text:
        return ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]
    return ["\n--- მიმდინარე საუბრის ისტორია ---", summary_text]
