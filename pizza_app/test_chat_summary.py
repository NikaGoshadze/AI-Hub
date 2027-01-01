from pizza_app.chat_summary import EMPTY_SUMMARY_MESSAGE, SUMMARY_HEADER, summary_lines


def test_summary_lines_for_missing_summary():
    assert summary_lines(None) == ["", EMPTY_SUMMARY_MESSAGE]



def test_summary_lines_for_empty_summary():
    assert summary_lines("") == ["", EMPTY_SUMMARY_MESSAGE]



def test_summary_lines_for_populated_summary():
    summary = "პირველი შეკვეთა: პეპერონი"
    assert summary_lines(summary) == ["", SUMMARY_HEADER, summary]
