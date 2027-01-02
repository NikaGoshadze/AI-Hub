from pizza_app.chat_summary import summary_lines


def test_summary_lines_missing_summary_returns_system_message():
    assert summary_lines(None) == ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]


def test_summary_lines_empty_summary_returns_system_message():
    assert summary_lines("") == ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]


def test_summary_lines_populated_summary_returns_title_and_summary():
    assert summary_lines("საუბრის შეჯამება") == [
        "\n--- მიმდინარე საუბრის ისტორია ---",
        "საუბრის შეჯამება",
    ]
