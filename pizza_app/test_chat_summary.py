from pizza_app.chat_summary import summary_lines


def test_summary_lines_for_missing_summary_returns_no_history_message():
    assert summary_lines(None) == ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]


def test_summary_lines_for_empty_summary_returns_no_history_message():
    assert summary_lines("") == ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]


def test_summary_lines_for_populated_summary_returns_header_and_summary_text():
    summary = "\nFirst line\nSecond line"
    assert summary_lines(summary) == ["\n--- მიმდინარე საუბრის ისტორია ---", summary]
