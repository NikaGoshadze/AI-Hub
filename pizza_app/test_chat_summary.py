from pizza_app.chat_summary import summary_lines


def test_summary_lines_missing_summary():
    assert summary_lines(None) == ["[System: ჯერ საუბრის ისტორია არ არის."]


def test_summary_lines_empty_summary_matches_missing_summary():
    assert summary_lines("") == ["[System: ჯერ საუბრის ისტორია არ არის."]
    assert summary_lines("") == summary_lines(None)


def test_summary_lines_populated_summary_preserves_text():
    summary = "პირველი შეკვეთა: 2 პიცა და 1 სასმელი"
    assert summary_lines(summary) == [
        "--- მიმდინარე საუბრის ისტორია ---",
        summary,
    ]
