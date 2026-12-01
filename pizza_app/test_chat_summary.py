import pizza_app.chat_summary as chat_summary


def test_summary_lines_returns_missing_message_for_none():
    assert chat_summary.summary_lines(None) == "\n[System: ჯერ საუბრის ისტორია არ არის.]"


def test_summary_lines_returns_missing_message_for_empty_string():
    assert chat_summary.summary_lines("") == "\n[System: ჯერ საუბრის ისტორია არ არის.]"


def test_summary_lines_returns_heading_and_raw_summary_text():
    summary = "Line 1\nLine 2"
    assert chat_summary.summary_lines(summary) == "\n--- მიმდინარე საუბრის ისტორია ---\n" + summary
