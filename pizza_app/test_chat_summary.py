from pizza_app.chat_summary import summary_lines


def test_summary_lines_missing_summary_returns_system_message():
    assert summary_lines(None) == ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]


def test_summary_lines_empty_summary_returns_system_message():
    assert summary_lines("") == ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]


def test_summary_lines_populated_summary_returns_heading_and_content():
    assert summary_lines("1) პიცა\n2) სასმელი") == [
        "\n--- მიმდინარე საუბრის ისტორია ---",
        "1) პიცა\n2) სასმელი",
    ]
