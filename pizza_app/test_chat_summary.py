from pizza_app.chat_summary import NO_HISTORY_MESSAGE, SUMMARY_HEADER, summary_lines


def test_summary_lines_missing_summary_returns_no_history_message():
    assert summary_lines(None) == ["", NO_HISTORY_MESSAGE]


def test_summary_lines_empty_summary_returns_no_history_message():
    assert summary_lines("") == ["", NO_HISTORY_MESSAGE]


def test_summary_lines_populated_summary_returns_header_and_text():
    summary = "მომხმარებელმა მოითხოვა მარგერიტა და წყალი."
    assert summary_lines(summary) == ["", SUMMARY_HEADER, summary]
