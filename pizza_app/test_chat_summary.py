from pizza_app.chat_summary import summary_lines


def test_summary_lines_missing_summary_returns_system_message():
    assert summary_lines(None) == ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]


def test_summary_lines_empty_summary_returns_system_message():
    assert summary_lines("") == ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]


def test_summary_lines_populated_summary_returns_header_and_summary():
    summary = "პიცა და სასმელი დადასტურებულია"
    assert summary_lines(summary) == ["\n--- მიმდინარე საუბრის ისტორია ---", summary]


def test_summary_lines_missing_and_empty_are_equivalent():
    assert summary_lines(None) == summary_lines("")
