from pizza_app.chat_summary import summary_lines


def test_summary_lines_missing_summary_uses_no_history_line():
    assert summary_lines(None) == ["", "[System: ჯერ საუბრის ისტორია არ არის.]"]


def test_summary_lines_empty_summary_uses_no_history_line():
    assert summary_lines("") == ["", "[System: ჯერ საუბრის ისტორია არ არის.]"]


def test_summary_lines_populated_summary_returns_header_and_text():
    assert summary_lines("პირველი შეკვეთა\nმეორე შეკვეთა") == [
        "",
        "--- მიმდინარე საუბრის ისტორია ---",
        "პირველი შეკვეთა\nმეორე შეკვეთა",
    ]
