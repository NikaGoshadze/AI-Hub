from pizza_app.chat_summary import summary_lines


def test_summary_lines_missing_summary_returns_system_message():
    assert summary_lines(None) == ["", "[System: ჯერ საუბრის ისტორია არ არის.]"]


def test_summary_lines_empty_summary_returns_system_message():
    assert summary_lines("") == ["", "[System: ჯერ საუბრის ისტორია არ არის.]"]


def test_summary_lines_populated_summary_returns_header_and_text():
    summary = "პიცა: მარგერიტა\nსასმელი: წყალი"
    assert summary_lines(summary) == ["", "--- მიმდინარე საუბრის ისტორია ---", summary]