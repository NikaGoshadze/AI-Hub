from pizza_app.chat_summary import summary_lines


def test_summary_lines_for_missing_summary():
    assert summary_lines(None) == ["[System: ჯერ საუბრის ისტორია არ არის.]"]


def test_summary_lines_for_empty_summary():
    assert summary_lines("") == ["[System: ჯერ საუბრის ისტორია არ არის.]"]


def test_summary_lines_for_populated_summary_preserves_text():
    summary = "Line 1\nLine 2"

    assert summary_lines(summary) == [
        "--- მიმდინარე საუბრის ისტორია ---",
        summary,
    ]
