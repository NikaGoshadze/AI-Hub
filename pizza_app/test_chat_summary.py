from pizza_app.chat_summary import summary_lines


def test_summary_lines_missing_and_empty_summary():
    expected = ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    assert summary_lines(None) == expected
    assert summary_lines("") == expected


def test_summary_lines_populated_summary():
    summary = "პიცა მარგარიტა და წყალი"

    assert summary_lines(summary) == [
        "\n--- მიმდინარე საუბრის ისტორია ---",
        summary,
    ]
