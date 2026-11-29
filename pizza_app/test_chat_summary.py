from pizza_app.chat_summary import summary_lines


def test_summary_lines_treats_missing_and_empty_the_same():
    assert summary_lines(None) == ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]
    assert summary_lines("") == ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]


def test_summary_lines_returns_header_and_summary_for_populated_text():
    assert summary_lines("დღევანდელი შეკვეთა: პიცა") == [
        "\n--- მიმდინარე საუბრის ისტორია ---",
        "დღევანდელი შეკვეთა: პიცა",
    ]
