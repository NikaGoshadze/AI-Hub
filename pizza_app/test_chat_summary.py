from pizza_app.chat_summary import summary_lines


def test_summary_lines_missing_and_empty_are_identical():
    expected = ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]

    assert summary_lines(None) == expected
    assert summary_lines("") == expected


def test_summary_lines_preserves_populated_output_formatting():
    summary = "line one\nline two"

    assert summary_lines(summary) == ["\n--- მიმდინარე საუბრის ისტორია ---", summary]
