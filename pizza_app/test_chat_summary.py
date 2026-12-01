from pizza_app.chat_summary import summary_lines


def test_summary_lines_when_missing():
    assert summary_lines(None) == ["\n[System: ჯერ საუბრის ისტორია არ არის."]


def test_summary_lines_when_empty():
    assert summary_lines("") == ["\n[System: ჯერ საუბრის ისტორია არ არის."]


def test_summary_lines_when_populated():
    assert summary_lines("საუბრის შეჯამება") == [
        "\n--- მიმდინარე საუბრის ისტორია ---",
        "საუბრის შეჯამება",
    ]
