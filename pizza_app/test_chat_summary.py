from pizza_app.chat_summary import summary_lines


def test_summary_lines_for_missing_summary():
    assert summary_lines(None) == ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]


def test_summary_lines_for_empty_summary():
    assert summary_lines("") == ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]


def test_summary_lines_for_populated_summary_preserves_leading_newline_text():
    summary = "\n--- მიმდინარე საუბრის ისტორია ---\nUser: hello\nGino: გამარჯობა"
    assert summary_lines(summary) == ["\n--- მიმდინარე საუბრის ისტორია ---", summary]
