from pizza_app.chat_summary import NO_HISTORY_MESSAGE, SUMMARY_HEADER, summary_lines


def test_summary_lines_for_missing_summary():
    assert summary_lines(None) == ["\n" + NO_HISTORY_MESSAGE]


def test_summary_lines_for_empty_summary():
    assert summary_lines("") == ["\n" + NO_HISTORY_MESSAGE]


def test_summary_lines_for_populated_summary():
    summary = "First turn\nSecond turn"
    assert summary_lines(summary) == ["\n" + SUMMARY_HEADER, summary]
