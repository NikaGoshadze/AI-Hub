from pizza_app.chat_summary import summary_lines


def test_summary_lines_for_missing_summary():
    assert summary_lines(None) == ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]


def test_summary_lines_for_empty_summary():
    assert summary_lines("") == ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]


def test_summary_lines_for_populated_summary():
    assert summary_lines("Line 1\nLine 2") == [
        "\n--- მიმდინარე საუბრის ისტორია ---",
        "Line 1\nLine 2",
    ]
