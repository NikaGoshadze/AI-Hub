from pizza_app.chat_summary import summary_lines


def test_summary_lines_missing_summary_returns_single_system_line():
    assert summary_lines(None) == ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]


def test_summary_lines_empty_summary_returns_single_system_line():
    assert summary_lines("") == ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]


def test_summary_lines_populated_summary_returns_header_and_raw_text():
    summary = "First turn\nSecond turn"
    assert summary_lines(summary) == [
        "\n--- მიმდინარე საუბრის ისტორია ---",
        summary,
    ]
